
import sqlite3
import uuid



class Car:
    def __init__(self, brand, model, km, year, plate_number, uuid_str=None):
        self.id = uuid_str or str(uuid.uuid4()) 
        self.brand = brand
        self.model = model
        self.km = km
        self.year = year
        self.plate_number = plate_number

    def show_info(self):
        print(f'{self.brand}, {self.model}, {self.km}, {self.year}, {self.plate_number}, ID: {self.id}')

class Electric(Car):
    def __init__(self, brand, model, km, year, plate_number, battery):
        super().__init__(brand, model, km, year, plate_number)
        self.battery = battery
    def show_info(self):
            super().show_info()
            print(f'{self.battery} ')
    
class Gas(Car):
    def __init__(self, brand, model, km, year, plate_number, cc):
        super().__init__(brand, model, km, year, plate_number)
        self.cc = cc
    def show_info(self):
            super().show_info()
            print(f'{self.cc} cc')



def get_connection(db_path="asil_car_service.db"):
    conn = sqlite3.connect(db_path, timeout=5.0)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    conn.execute("PRAGMA journal_mode = WAL;")
    return conn



def create_tables(conn):
    with conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS cars (
                id TEXT PRIMARY KEY,
                brand TEXT NOT NULL,
                model TEXT NOT NULL,
                km INTEGER NOT NULL CHECK(km >= 0),
                year INTEGER NOT NULL CHECK(year BETWEEN 1900 AND 2100),
                plate_number TEXT NOT NULL UNIQUE,
                battery INTEGER,
                cc FLOAT,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                deleted_at TEXT
            );
        """)
        conn.execute("CREATE INDEX IF NOT EXISTS idx_cars_brand_model ON cars(brand, model);")
        conn.execute("CREATE UNIQUE INDEX IF NOT EXISTS idx_cars_plate ON cars(plate_number);")






def insert_car(conn, car: Car):
    try:
        with conn:
            row = conn.execute("""
    SELECT brand, model, km, year, plate_number, battery, cc, deleted_at
    FROM cars WHERE plate_number = ? AND deleted_at IS NULL
""", (car.plate_number,)).fetchone()

            if row:
                return False
                   
            conn.execute("""
                INSERT INTO cars (id, brand, model, km, year, plate_number, battery, cc)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (car.id, car.brand, car.model, car.km, car.year, car.plate_number,
                  getattr(car, "battery", None), getattr(car, "cc", None)))
        return True
    except sqlite3.IntegrityError as e:
        return False
     
    

    
def drop_car(conn, plate_number):
    with conn:
        row = conn.execute(
            "SELECT brand, model FROM cars WHERE plate_number=? AND deleted_at IS NULL",
            (plate_number,)
        ).fetchone()
        if not row:
            print("No active vehicle found."); return False
        cur = conn.execute(
            "UPDATE cars SET deleted_at=CURRENT_TIMESTAMP WHERE plate_number=? AND deleted_at IS NULL",
            (plate_number,)
        )
        print(f"{row['brand']} {row['model']} archived." if cur.rowcount==1 else "Archive failed.")
        return cur.rowcount==1



def list_vehicles(conn):
        
        cursor = conn.execute("""
            SELECT id, brand, model, year, plate_number, cc, battery
            FROM cars
            WHERE deleted_at IS NULL
        """)
        rows = cursor.fetchall()

        if not rows:
            print("No vehicles found.")
            return

        for i, row in enumerate(rows, start=1):
            print(f"{i}. {row['brand']} {row['model']} ({row['year']}) - Plate: {row['plate_number']} - ID: {row['id']} - CC: {row['cc']} - BATTERY {row['battery']}")



def create_vehicle(conn):
        while True:
            try:
                print(' welcom to vehicle creation section\n' \
                '  \n' \
                ' for electrical vehicle push 1\n' \
                ' for gasoline based vehicle push 2\n' \
                ' for prevous page push "q" ')
                select = input(' Please do your choise ')
                if select not in ("1", "2", "q"):
                    print("Invalid choice.")
                    continue
                if select == "q":
                    
                    return
                brand = input(" enter your car's brand: ")
                model = input(" enter your car's model: ")
                km = int(input(" enter your car's km: "))
                year = int(input(" enter your car's year: "))
                plate_number = input(" enter your car's plate number: ")
                if km < 0: raise ValueError("km >= 0")
                if not (1900 <= year <= 2100): raise ValueError("year 1900..2100")
                if not plate_number.strip(): raise ValueError("empty plate")
                if select.isdigit():
                    select = int(select)
                    if select == 1:
                                battery = int(input('please enter your cars battery: '))

                                car = Electric(brand, model, km, year, plate_number, battery)
                                result = insert_car(conn, car)
                                if result:
                                    print("Vehicle added successfully.")
                                    return
                                else:
                                     print(f"{car.plate_number} is already exist in the system")

                    if select == 2:
                        
                                cc = float(input('please enter your cars cc: '))
                            
                                car = Gas(brand, model, km, year, plate_number, cc)
                                result = insert_car(conn, car)
                                if result:
                                    print("Vehicle added successfully.")
                                    return
                                else:
                                     print(f"{car.plate_number} is already exist in the system")
          

            except ValueError as ve:
                print(f"Input error: {ve}")


def delete_vehicle(conn):

    try:
        plate_number = input('Please enter your car plate_number: ').strip()
        drop_car(conn, plate_number)
    except sqlite3.Error as e:
        print(f"Database error: {e}")

def update_car(conn):
     try:
        plate_number = input('enter plate number which you want to update car')
        if not plate_number:
            print(' you didnt enter a plate number ')
            return False
        row = conn.execute("""
        SELECT brand, model, km, year, plate_number, battery, cc, deleted_at
        FROM cars WHERE plate_number = ?
                            """, (plate_number,)).fetchone()
        
        if not row or row["deleted_at"] is not None:
            print("No active vehicle found for that plate."); return
        
        brand_in = input(f"brand [{row['brand']}]: ").strip()
        model_in = input(f"model [{row['model']}]: ").strip()
        km_in    = input(f"km [{row['km']}]: ").strip()
        year_in  = input(f"year [{row['year']}]: ").strip()


        brand = brand_in or row['brand']
        model = model_in or row['model']
        km    = int(km_in) if km_in else row['km']
        year  = int(year_in) if year_in else row['year']

        if plate_number:
             type_of = input("Type e or g for (Electric/Gas): ").strip().lower()
             if type_of in ("electric", "e"):
                 battery_in = input(f"battery [{row['battery']}]: ").strip()
                 battery = int(battery_in) if battery_in else row['battery']
                 car = Electric(brand, model, km, year, plate_number, battery)
             elif type_of in ("gas", "g"):
                 cc_in = input(f"cc [{row['cc']}]: ").strip()
                 cc = float(cc_in) if cc_in else row['cc']
                 car = Gas(brand, model, km, year, plate_number, cc)
             else:
                 print("Invalid type."); return
             
             with conn:
                  cur = conn.execute("""
                UPDATE cars
                SET brand=?, model=?, km=?, year=?, battery=?, cc=?, deleted_at=NULL
                WHERE plate_number=? AND (deleted_at IS NULL OR deleted_at = '')
                  
                  """,(car.brand, car.model, car.km, car.year,
                    getattr(car, "battery", None), getattr(car, "cc", None),
                    plate_number))
                  
             if cur.rowcount == 0:
                print("No vehicle found for that plate.")
                return False
             print(f"Existing plate '{plate_number}' updated.")
             return True
     except sqlite3.Error as e:
          print(f' an error accured {e}')


def report(conn):
    cur = conn.execute("""
        SELECT brand, model, km
        FROM cars
        WHERE deleted_at IS NULL
        ORDER BY km DESC
        LIMIT 1
    """)
    row = cur.fetchone()

    if not row:
        print(" *** there is no car to report ***")
        return

    brand, model, km = row
    print(f" ** the most high km car is: {brand} {model} and it has {km} km **")

        




def menu():
    conn = get_connection()
    try:
        create_tables(conn)
        while True:
            print(
                "\n*****sdgdsa***********\n"
                "1Add a new vehicle\n"
                "2Delete a vehicle\n"
                "3List all vehicles\n"
                "4Update vehicle\n"
                "5Report vehicle\n"
                "6Exit the program\n"
                "******sadfgdg*******"
            )

            choice = input("Please select an option: ").strip()

            if choice == "1":
                create_vehicle(conn)
            elif choice == "2":
                delete_vehicle(conn)
            elif choice == "3":
                list_vehicles(conn)
            elif choice == "4":
                update_car(conn)
            elif choice== "5":
                 report(conn)
            elif choice == "6":
                print("Exiting program goodbye")
                break

            else:
                print(" Invalid choice. Please select 1, 2, 3, or 4.")
    finally:
         conn.close()

menu()








