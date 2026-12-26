# Race test on a throwaway PostgreSQL 16. Needs psycopg. Set PG_DSN.
import os
import psycopg, threading, random, time
D=os.environ['PG_DSN']
N=500
A=psycopg.connect(D,autocommit=True)
A.execute('drop table if exists f, obj; create table f(id int primary key, state text); create table obj(id int primary key)')
def run(first, second, safe):
    A.execute('truncate f, obj')
    A.execute('insert into f select g,%s from generate_series(1,%s) g',(first,N))
    A.execute('insert into obj select g from generate_series(1,%s) g',(N,))
    a,b=psycopg.connect(D,autocommit=True),psycopg.connect(D,autocommit=True)
    for i in range(1,N+1):
        bar=threading.Barrier(2)
        def act(c, to, drop):
            bar.wait(); time.sleep(random.random()*0.003)
            if safe:
                won=c.execute('update f set state=%s where id=%s and state=%s',(to,i,first)).rowcount==1
            else:
                won=c.execute('select state from f where id=%s',(i,)).fetchone()[0]==first
                if won:
                    time.sleep(random.random()*0.003)
                    c.execute('update f set state=%s where id=%s',(to,i))
            if won and drop: c.execute('delete from obj where id=%s',(i,))
        t=[threading.Thread(target=act,args=(a,second[0],False)),threading.Thread(target=act,args=(b,second[1],True))]
        [x.start() for x in t]; [x.join() for x in t]
    return A.execute('select count(*) from f left join obj using(id) where obj.id is null and f.state=%s',(second[0],)).fetchone()[0]
for name,first,sec in (('restore vs purge','deleted',('clean','purging')),('complete vs expiry','uploading',('scanning','expired'))):
    for safe in (False,True):
        r=[run(first,sec,safe) for _ in range(3)]
        print(name,'conditional' if safe else 'check-then-write','kept rows with no bytes:',r,'of',N)
