# Run against a throwaway S3-compatible server (Versity S3 Gateway 1.12).
# Needs boto3 and requests. Set S3_ENDPOINT, S3_KEY, S3_SECRET.
import boto3, requests, socket, time, hashlib, base64, os, sys
from urllib.parse import urlsplit
from botocore.config import Config
s3 = boto3.client('s3', endpoint_url=os.environ['S3_ENDPOINT'], aws_access_key_id=os.environ['S3_KEY'],
  aws_secret_access_key=os.environ['S3_SECRET'], region_name='us-east-1',
  config=Config(signature_version='s3v4', request_checksum_calculation='when_required'))
B='files'
try: s3.create_bucket(Bucket=B)
except Exception as e: print('bucket', e)
M=5*1024*1024
data=[os.urandom(8*1024*1024) for _ in range(3)]+[os.urandom(1000)]
def url(op, exp=300, **p): return s3.generate_presigned_url(op, Params=dict(Bucket=B,**p), ExpiresIn=exp)
def parts(k,u): return s3.list_parts(Bucket=B,Key=k,UploadId=u).get('Parts',[])
k='a'; u=s3.create_multipart_upload(Bucket=B,Key=k)['UploadId']
purl=lambda n: url('upload_part', Key=k, UploadId=u, PartNumber=n)
for n in (1,2): print('part',n,requests.put(purl(n),data=data[n-1]).status_code)
# cut connection half way through part 3
p=urlsplit(purl(3)); c=socket.create_connection((p.hostname,p.port))
c.sendall(f'PUT {p.path}?{p.query} HTTP/1.1\r\nHost: {p.netloc}\r\nContent-Length: {len(data[2])}\r\n\r\n'.encode()+data[2][:len(data[2])//2]); time.sleep(1); c.close(); time.sleep(2)
print('listed after cut', [(x['PartNumber'],x['Size']) for x in parts(k,u)])
try: s3.head_object(Bucket=B,Key=k); print('object visible')
except Exception as e: print('object before complete:', e.response['Error']['Code'])
# corrupted part with checksum
good=data[2]; bad=bytes([good[0]^1])+good[1:]
md5=base64.b64encode(hashlib.md5(good).digest()).decode()
mu=url('upload_part', Key=k, UploadId=u, PartNumber=3, ContentMD5=md5)
r=requests.put(mu,data=bad,headers={'Content-MD5':md5}); print('corrupt part, md5 signed', r.status_code, r.text[-200:])
r=requests.put(purl(3),data=good); print('resent', r.status_code)
oldp=purl(1)
requests.put(purl(4),data=data[3])
L=[{'PartNumber':x['PartNumber'],'ETag':x['ETag']} for x in parts(k,u)]
s3.complete_multipart_upload(Bucket=B,Key=k,UploadId=u,MultipartUpload={'Parts':L})
body=s3.get_object(Bucket=B,Key=k)['Body'].read(); print('whole matches', body==b''.join(data))
r=requests.put(oldp,data=os.urandom(M)); print('part URL after complete', r.status_code, r.text[r.text.find('<Code>'):][:60])
print('object unchanged', s3.get_object(Bucket=B,Key=k)['Body'].read()==body)
try: s3.complete_multipart_upload(Bucket=B,Key=k,UploadId=u,MultipartUpload={'Parts':L}); print('second complete ok')
except Exception as e: print('second complete', e.response['Error']['Code'])
# single signed PUT, reused after a "scan"
pu=url('put_object', Key='s')
requests.put(pu,data=b'harmless'); seen=s3.get_object(Bucket=B,Key='s')['Body'].read()
r=requests.put(pu,data=b'swapped'); print('single PUT reused', r.status_code, seen, s3.get_object(Bucket=B,Key='s')['Body'].read())
# download URL after revocation, and range
g=url('get_object', exp=4, Key=k, ResponseContentDisposition='attachment', ResponseContentType='application/octet-stream')
r=requests.get(g,headers={'Range':'bytes=100-199'}); print('range', r.status_code, r.content==body[100:200], r.headers.get('content-disposition'), r.headers.get('content-type'))
slow=requests.get(g,stream=True); first=slow.raw.read(1000)
r=requests.get(g.replace('attachment','inline')); print('tampered', r.status_code)
time.sleep(6)
print('after expiry new request', requests.get(g).status_code)
rest=slow.raw.read(); print('started download finished after expiry', first+rest==body, len(rest))
# part bigger than planned
u2=s3.create_multipart_upload(Bucket=B,Key='big')['UploadId']
r=requests.put(url('upload_part',Key='big',UploadId=u2,PartNumber=1),data=os.urandom(20*1024*1024)); print('20 MB into a planned 8 MB part', r.status_code)
