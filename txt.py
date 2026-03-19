import MySQLdb

db=MySQLdb.connect("localhost","root","","jai1")
cursor=db.cursor()

sql="create table emp2(id int primary key auto_increment,name varchar(50),email varchar(50))"

cursor.execute(sql)

db.close()
