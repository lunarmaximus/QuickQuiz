import mysql.connector as sqltor
from mysql.connector import Error
user = input("Enter MySQL username: ")
passwd = input("Enter MySQL password: ")
try:
    mycon = sqltor.connect(host='localhost',user=user,passwd=passwd,database='QuickQuiz')
    cursor = mycon.cursor()
except Error as err:
    if err.errno == 1049:
        mycon = sqltor.connect(host='localhost', user=user, passwd=passwd)
        cursor=mycon.cursor()
        cursor.execute('CREATE database QuickQuiz')
        cursor.execute('CREATE TABLE tableindex (id INT AUTO_INCREMENT PRIMARY KEY, tablename TEXT)')
        mycon.commit()
        mycon.database='QuickQuiz'
    else:
        print("Connection Error:", err)
        raise SystemExit

def showset(setname):
    if not setname.isalnum():
        print("Invalid set name")
        return
    try:
        cursor.execute(f"SELECT * FROM {setname}")
        val1=cursor.fetchall()
        for sets in val1:
            print(sets)
    except Error as e:
        print('ERROR:', e)

def studyset(setname):
    if not setname.isalnum():
        print("Invalid set name")
        return
    try:
        cursor.execute(f"SELECT * FROM {setname}")
        correct=0
        incorrect=0
        rows=cursor.fetchall()
        for question in rows:
            print(question[1],'?',sep='')
            print(' a:',question[2],'\n','b:',question[3],'\n','c:',question[4],'\n','d:',question[5])
            while True:
                try_answering = str(input('Choose the correct option (a/b/c/d):'))
                if try_answering not in ('a', 'b', 'c', 'd'):
                    print('Invalid option. Try again.')
                    continue
                break
            if try_answering == str(question[6]):
                print('You got it :)')
                correct+=1
            else:
                print('Nope! The right answer is',str(question[6]))
                incorrect+=1
        print('You got',correct,'question(s) correct and',incorrect,'question(s) incorrect!')
        if correct>incorrect:
            print('Great job :)')
        else:
            print('Keep working hard :)')
    except Error as e:
        print('ERROR:', e)



def insertquestion(setname):
    if not setname.isalnum():
        print("Invalid set name")
        return
    try:
        question=str(input('Enter the question:'))
        a = str(input('Enter option a:'))
        b = str(input('Enter option b:'))
        c = str(input('Enter option c:'))
        d = str(input('Enter option d:'))
        answer = str(input('What is the correct option out of a, b, c, and d:'))
        query3 = f"INSERT INTO {setname} (question,a,b,c,d,answer) VALUES (%s,%s,%s,%s,%s,%s)"
        cursor.execute(query3, (question, a, b, c, d, answer))
        mycon.commit()
        print('INSERTION SUCCESSFUL')
    except Error as e:
        print('ERROR:',e)


def removequestion(setname):
    if not setname.isalnum():
        print("Invalid set name")
        return
    try:
        val5=int(input('Enter id of question you would like to delete:'))
    except ValueError:
        print('INVALID INPUT: PLEASE ENTER AN INTEGER')
        return
    try:
        cursor.execute(f"DELETE FROM {setname} WHERE id=%s",(val5,))
        mycon.commit()
        print('REMOVAL SUCCESSFUL')
    except Error as e:
        print('ERROR:',e)

def deleteset(setname):
    if not setname.isalnum():
        print("Invalid set name")
        return
    try:
        cursor.execute(f"DROP TABLE {setname}")
        cursor.execute("DELETE FROM tableindex WHERE tablename=%s",(setname,))
        mycon.commit()
        print('DELETION SUCCESSFUL')
    except Error as e:
        print('ERROR:',e)
print('---Welcome to QuickQuiz---')
print('Remember to only use alphanumerical characters-- NO SPECIAL CHARACTERS LIKE ?,!,@,#,$,&,*')
while True:
    try:
        choice1 = int(input('What would you like to do?\n1. Create a new set\n2. Open existing set'))
    except ValueError:
        print('INVALID INPUT: PLEASE ENTER EITHER 1 OR 2')
        continue
    if choice1 == 1:
        name1 = input('What would you like to name your set (Remember to only use letters without spaces):')
        query1 = f'CREATE TABLE `{name1}` (id INT AUTO_INCREMENT PRIMARY KEY, question TEXT, a TEXT, b TEXT, c TEXT, d TEXT, answer CHAR(1))'
        query2 = "INSERT INTO tableindex (tablename) VALUES (%s)"
        cursor.execute(query1)
        cursor.execute(query2, (name1,))
        mycon.commit()
        continue
    if choice1 == 2:
        print('LIST OF SETS:')
        cursor.execute('SELECT * FROM tableindex')
        tup=cursor.fetchall()
        for i in tup:
            print(i[1])
        name2 = str(input('Select an existing set to study or modify:'))
        existing_sets = [row[1] for row in tup]
        if name2 not in existing_sets:
            print ('ERROR: SET NOT FOUND')
            continue
        while True:
            try:
                choice2 = int(input('What Would you like to do?\n 1. Show Set\n 2. Study Set\n 3. Insert Question\n 4. Remove Question\n 5. Delete set\n 6. Return to Menu'))
            except ValueError:
                print('INVALID INPUT: PLEASE ENTER EITHER 1, 2, 3, 4, 5 OR 6')
                continue
            if choice2 == 1:
                showset(name2)
            elif choice2 == 2:
                studyset(name2)
            elif choice2 == 3:
                insertquestion(name2)
            elif choice2 == 4:
                removequestion(name2)
            elif choice2 == 5:
                deleteset(name2)
                break
            elif choice2 == 6:
                break