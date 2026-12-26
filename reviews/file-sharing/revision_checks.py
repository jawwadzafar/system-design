# Checks added in revision 1. Throwaway Versity S3 Gateway 1.12 and PostgreSQL 16.
# Needs boto3, requests, psycopg. Set S3_ENDPOINT, S3_KEY, S3_SECRET, PG_DSN.
import os, hashlib, base64
import boto3, requests, psycopg
from botocore.config import Config
s3 = boto3.client('s3', endpoint_url=os.environ['S3_ENDPOINT'], aws_access_key_id=os.environ['S3_KEY'],
  aws_secret_access_key=os.environ['S3_SECRET'], region_name='us-east-1',
  config=Config(signature_version='s3v4', request_checksum_calculation='when_required'))
B = 'files'; MB = 1024 * 1024
try: s3.create_bucket(Bucket=B)
except Exception as e: print('bucket', e)
def err(f):
    try: f(); return 'ok'
    except Exception as e: return e.response['Error']['Code']
def start(k): return s3.create_multipart_upload(Bucket=B, Key=k)['UploadId']
def url(k, u, n, **p):
    return s3.generate_presigned_url('upload_part', Params=dict(Bucket=B, Key=k, UploadId=u, PartNumber=n, **p), ExpiresIn=300)
def listed(k, u): return s3.list_parts(Bucket=B, Key=k, UploadId=u).get('Parts', [])
def done(k, u, parts):
    s3.complete_multipart_upload(Bucket=B, Key=k, UploadId=u,
        MultipartUpload={'Parts': [{'PartNumber': p['PartNumber'], 'ETag': p['ETag']} for p in parts]})

print('-- signed length and checksum')
good = os.urandom(8 * MB); md5 = base64.b64encode(hashlib.md5(good).digest()).decode()
u = start('len'); a = url('len', u, 1, ContentLength=8 * MB, ContentMD5=md5)
print('signed headers', a.split('X-Amz-SignedHeaders=')[1].split('&')[0])
def put(body, h={'Content-MD5': md5}):
    r = requests.put(a, data=body, headers=h); c = r.text
    return r.status_code, c[c.find('<Code>') + 6:c.find('</Code>')] if '<Code>' in c else ''
print('20 MiB', put(os.urandom(20 * MB)))
print('1 byte short', put(good[:-1]))
print('flipped bit', put(bytes([good[0] ^ 1]) + good[1:]))
print('no checksum header', put(good, {}))
print('exact', put(good), [p['Size'] for p in listed('len', u)])

print('-- purge: abort, then delete')
u = start('p'); requests.put(url('p', u, 1), data=b'x' * 100); done('p', u, listed('p', u))
for attempt in (1, 2):
    print('abort', err(lambda: s3.abort_multipart_upload(Bucket=B, Key='p', UploadId=u)),
          '| object after abort', err(lambda: s3.head_object(Bucket=B, Key='p')),
          '| delete', err(lambda: s3.delete_object(Bucket=B, Key='p')),
          '| object after delete', err(lambda: s3.head_object(Bucket=B, Key='p')))

print('-- part swapped between listing and join')
u = start('s'); requests.put(url('s', u, 1), data=b'a' * 100); old = listed('s', u)
requests.put(url('s', u, 1), data=b'b' * 100)
print('join with listed ETag', err(lambda: done('s', u, old)))

print('-- SQL')
db = psycopg.connect(os.environ['PG_DSN'], autocommit=True)
db.execute('''drop table if exists files, accounts;
create table accounts(id int primary key, used bigint);
create table files(id int primary key, owner_id int, size bigint, state text,
  deleted_at timestamptz, rejected_at timestamptz);
insert into accounts values (1, 600);
insert into files values
 (1,1,100,'deleted', now()-interval '31 days', null),
 (2,1,100,'deleted', now()-interval '1 day', null),
 (3,1,100,'uploading', null, null),
 (4,1,100,'rejected', null, now()-interval '8 days'),
 (5,1,100,'rejected', null, now()),
 (6,1,100,'scanning', null, null)''')
def run(sql, *a): return db.execute(sql, a).rowcount
claim = """UPDATE files SET state = 'purging' WHERE id = %s AND state = 'deleted'
  AND deleted_at < now() - interval '30 days'"""
print('claim old, recent deleted', run(claim, 1), run(claim, 2))
move = 'UPDATE files SET state = %s WHERE id = %s AND state = %s'
print('complete, retry', run(move, 'completing', 3, 'uploading'), run(move, 'completing', 3, 'uploading'))
rej = """UPDATE files SET state = 'purging' WHERE id = %s AND state = 'rejected'
  AND rejected_at < now() - interval '7 days'"""
print('claim old, new rejected', run(rej, 4), run(rej, 5))
gone = """WITH gone AS (
  DELETE FROM files WHERE id = %s AND state = 'purging' RETURNING owner_id, size)
UPDATE accounts a SET used = a.used - gone.size FROM gone WHERE a.id = gone.owner_id"""
for i in (1, 1, 4, 6):
    n = run(gone, i)
    print('finish purge of', i, 'rows', n, 'used', db.execute('select used from accounts').fetchone()[0])
