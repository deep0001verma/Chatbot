import psycopg2

# connect to postresql
connection=psycopg2.connect(
    database = "Datavisual",
    user = "Dashdata",
    password= "Dashdata",
    host= "localhost",
    port="5432"
)

cursor=connection.cursor()

table_info='''
create table STUDENT(NAME VARCHAR(25), CLASS VARCHAR(25),
SECTION VARCHAR(25), MARKS INT);
'''
cursor.execute(table_info)

cursor.execute('''insert into STUDENT values('Kiran','Data Science','A',90);''')
cursor.execute('''insert into STUDENT values('Rashmi','Machine Learning','B',85);''')
cursor.execute('''insert into STUDENT values('Rajesh','Software Engineering','A+',98);''')
cursor.execute('''insert into STUDENT values('Priya','Artificial Intelligence','B-',72);''')
cursor.execute('''insert into STUDENT values('Vikram','Computer Science','O',100);''')

print("The inserted records are :")

data_execute=cursor.execute('''select * from STUDENT;''')
data = cursor.fetchall()

for row in data:
    print(row)

connection.commit()
connection.close()     