import mysql.connector

class BookAddViewSearchUpdateDelete:
    
    def __init__(self):
        try:
            self.con = mysql.connector.connect(user="root",password="root",host="localhost",database="library_management")
            print(self.con)
        except:
            print("Connection failed")
            
    def add(self,title,author,category,total_copies,available_copies):
        try:
            if total_copies >= 0 and available_copies >= 0 and available_copies <= total_copies:
                cursor = self.con.cursor()
                query = "insert into books(title,author,category,total_copies,available_copies) values(%s,%s,%s,%s,%s)"
                data = (title,author,category,total_copies,available_copies)
                cursor.execute(query,data)
                self.con.commit()
                print("Data inserted successfully")
            else:
                print("Not available")
        except:
            print("Data insertion failed")
            
    def view(self):
        try:
            cursor = self.con.cursor()
            query = "select * from books where available_copies>0 order by title limit 20"
            cursor.execute(query)
            records = cursor.fetchall()
            if records:
                for row in records:
                    print(row)
            else:
                print("No available books found")
        except:
            print("Data viewing failed")

    def search(self,book_id,):
        try:
            cursor = self.con.cursor()
            query = "select * from books where book_id=%s"
            data = (book_id,)
            cursor.execute(query,data)
            record = cursor.fetchone()
            if record:
                print(record)
            else:
                print("No available book found")
        except:
            print("Data searching failed")        
    
    def update(self,book_id,available_copies):
        try:
            cursor = self.con.cursor()
            query = "update books set available_copies=%s where book_id=%s"
            data = (available_copies,book_id)
            cursor.execute(query,data)
            self.con.commit()
            if cursor.rowcount>0:
                print("Data updated successfully")
            else:
                print("No books found")
        except:
            print("Data updation failed")
            
    def delete(self,book_id):
        try:
            cursor = self.con.cursor()
            query = "delete from books where book_id=%s"
            data = (book_id,)
            cursor.execute(query,data)
            self.con.commit()
            if cursor.rowcount>0:
                print("Data deleted successfully")
            else:
                print("No books found")
        except:
            print("Data deletion failed")
    
    def libaray_summary(self):
        try:
            cursor = self.con.cursor()
            query = "select count(*),SUM(available_copies),AVG(total_copies) from books"

            cursor.execute(query)
            record = cursor.fetchone()

            print("Library Summary")
            print("Total number of books:",record[0])
            print("Total available copies:",record[1])
            print("Average total copies per book:",record[2])
        except:
            print("Summary failed")    

b = BookAddViewSearchUpdateDelete()
while(1):
    print("Menu Driven")
    print("1.Add")
    print("2.View")
    print("3.Search")
    print("4.Update")
    print("5.Delete")
    print("6.Library Summary")
    print("7.Exit")
    
    ch = int(input("Enter your choice:"))
    
    if ch == 1:
        t = input("Enter the title:")
        a = input("Enter the author name:")
        c = input("Enter the category:")
        to = int(input("Enter the total copies:"))
        av = int(input("Enter the available copies:"))
        b.add(t,a,c,to,av)
    elif ch == 2:
        b.view()
    elif ch == 3:
        i = int(input("Enter the book_id"))
        b.search(i)
    elif ch == 4:
        i = int(input("Enter the book_id:"))
        av = int(input("Enter the available copies:"))
        b.update(i,av)
    elif ch == 5:
        i = int(input("Enter the book_id:"))
        b.delete(i)
    elif ch == 6:
        b.libaray_summary()
    elif ch == 7:
        exit()
    else:
        print("Invalid Input")