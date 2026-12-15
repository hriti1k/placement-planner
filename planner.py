import argparse, sqlite3
from datetime import date
def main():
    p=argparse.ArgumentParser()
    sub=p.add_subparsers(dest="cmd",required=True)
    add=sub.add_parser("add");add.add_argument("company");add.add_argument("deadline",type=date.fromisoformat)
    sub.add_parser("list")
    status=sub.add_parser("status");status.add_argument("id",type=int);status.add_argument("value",choices=["applied","interview","offer","rejected"])
    a=p.parse_args()
    with sqlite3.connect("applications.db") as db:
        db.execute("CREATE TABLE IF NOT EXISTS applications(id INTEGER PRIMARY KEY, company TEXT NOT NULL, deadline TEXT NOT NULL, status TEXT NOT NULL)")
        if a.cmd=="add":
            if not a.company.strip():p.error("Company cannot be blank")
            db.execute("INSERT INTO applications(company,deadline,status) VALUES(?,?,'applied')",(a.company.strip(),a.deadline.isoformat()))
        elif a.cmd=="status":
            if not db.execute("UPDATE applications SET status=? WHERE id=?",(a.value,a.id)).rowcount:p.error("Unknown application")
        else:
            for row in db.execute("SELECT id,company,deadline,status FROM applications ORDER BY deadline,id"):print(*row,sep=" | ")
if __name__=="__main__":main()
