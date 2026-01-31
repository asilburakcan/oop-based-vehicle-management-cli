# Vehicle Service Management System

**GitHub Repository Title**: `vehicle-service-management`

**GitHub Description**: 
A command-line vehicle service management system built with Python and SQLite. Implements CRUD operations, OOP principles with inheritance, and soft delete functionality for electric and gas-powered vehicles.

---

## About the Project

This is a terminal-based application for managing vehicles in a car service. The program stores vehicle information in a SQLite database and allows you to add, view, update, and delete vehicle records.

## What It Does

The system manages two types of vehicles:
- Electric vehicles (with battery information)
- Gas-powered vehicles (with engine CC information)

Basic operations:
- Create: Add new vehicles to the database
- Read: View all active vehicles in a list
- Update: Modify existing vehicle information
- Delete: Remove vehicles from active records (soft delete)
- Report: Display the vehicle with the highest kilometer reading

## Technical Overview

### Programming Concepts Used

**Object-Oriented Programming (OOP)**
- Base class: `Car` - Contains common properties for all vehicles
- Child classes: `Electric` and `Gas` - Inherit from Car and add specific properties
- Inheritance allows code reuse and logical structure

**CRUD Operations**
- Create: `insert_car()` function adds new records
- Read: `list_vehicles()` function retrieves all active vehicles
- Update: `update_car()` function modifies existing records
- Delete: `drop_car()` function marks records as deleted (soft delete)

**Database (SQLite)**
- Single table named `cars` stores all vehicle data
- Uses UUID for unique record identification
- Soft delete implementation with `deleted_at` timestamp
- Unique constraint on plate numbers prevents duplicates

### Database Structure

```
cars table:
- id: Unique identifier (UUID)
- brand: Vehicle manufacturer
- model: Vehicle model name
- km: Current kilometer reading
- year: Manufacturing year
- plate_number: License plate (unique)
- battery: Battery capacity (for electric vehicles)
- cc: Engine displacement (for gas vehicles)
- created_at: Record creation timestamp
- deleted_at: Soft delete timestamp (NULL if active)
```

### Class Structure

```
Car (base class)
  Properties: id, brand, model, km, year, plate_number
  Method: show_info()

Electric (inherits from Car)
  Additional: battery
  
Gas (inherits from Car)
  Additional: cc
```

## How to Use

### Running the Program

```bash
python app.py
```

### Menu Operations

```
1. Add a new vehicle
2. Delete a vehicle
3. List all vehicles
4. Update vehicle
5. Report vehicle
6. Exit the program
```

### Adding a Vehicle

Choose option 1, then:
- Select vehicle type (1 = Electric, 2 = Gas)
- Enter brand, model, kilometer, year, and plate number
- For electric: enter battery capacity
- For gas: enter engine CC

### Viewing Vehicles

Choose option 3 to see all active vehicles with their complete information.

### Updating a Vehicle

Choose option 4, then:
- Enter the plate number of the vehicle to update
- Current values are shown in brackets
- Press Enter to keep the current value or type a new value

### Deleting a Vehicle

Choose option 2 and enter the plate number. The vehicle will be marked as deleted (soft delete) with a timestamp but remains in the database.

### Viewing Report

Choose option 5 to see which vehicle has the highest kilometer reading.

## Data Rules

- Kilometer must be 0 or greater
- Year must be between 1900 and 2100
- Plate number must be unique and cannot be empty
- Duplicate plates are rejected automatically

## Files Created

When you run the program, it creates:
- `asil_car_service.db` - Main database file
- `asil_car_service.db-shm` - SQLite shared memory file
- `asil_car_service.db-wal` - SQLite write-ahead log file

## Requirements

- Python 3.x
- sqlite3 module (included with Python)
- uuid module (included with Python)

## Current Limitations

- Only soft delete is implemented (records are marked as deleted, not removed)
- Report function shows only one metric (highest km)
- No user authentication
- No logging system
- No service status tracking (whether vehicle is currently in service)

---

# Araç Servis Yönetim Sistemi

## Proje Hakkında

Bu, bir araç servisindeki araçları yönetmek için terminal tabanlı bir uygulamadır. Program, araç bilgilerini bir SQLite veritabanında saklar ve araç kayıtlarını eklemenize, görüntülemenize, güncellemenize ve silmenize olanak tanır.

## Ne Yapar

Sistem iki tür aracı yönetir:
- Elektrikli araçlar (batarya bilgisi ile)
- Benzinli araçlar (motor CC bilgisi ile)

Temel işlemler:
- Oluşturma: Veritabanına yeni araç ekleme
- Okuma: Tüm aktif araçları liste halinde görüntüleme
- Güncelleme: Mevcut araç bilgilerini değiştirme
- Silme: Araçları aktif kayıtlardan çıkarma (soft delete)
- Rapor: En yüksek kilometre değerine sahip aracı gösterme, istenirse modifiye edilebilir (pandas, numpy ile analiz)

## Teknik Genel Bakış

### Kullanılan Programlama Kavramları

**Nesne Yönelimli Programlama (OOP)**
- Temel sınıf: `Car` - Tüm araçlar için ortak özellikleri içerir
- Alt sınıflar: `Electric` ve `Gas` - Car'dan miras alır ve özel özellikler ekler
- Kalıtım, kod tekrarını önler ve mantıksal yapı sağlar

**CRUD İşlemleri**
- Create: `insert_car()` fonksiyonu yeni kayıt ekler
- Read: `list_vehicles()` fonksiyonu tüm aktif araçları getirir
- Update: `update_car()` fonksiyonu mevcut kayıtları değiştirir
- Delete: `drop_car()` fonksiyonu kayıtları silinmiş olarak işaretler (soft delete)

**Veritabanı (SQLite)**
- `cars` adında tek tablo tüm araç verilerini saklar
- Benzersiz kayıt tanımlama için UUID kullanır
- `deleted_at` zaman damgası ile soft delete uygulanır
- Plaka numaraları üzerinde unique kısıtlama duplicate kayıtları önler

### Veritabanı Yapısı

```
cars tablosu:
- id: Benzersiz tanımlayıcı (UUID)
- brand: Araç markası
- model: Araç model adı
- km: Güncel kilometre değeri
- year: Üretim yılı
- plate_number: Plaka numarası (benzersiz)
- battery: Batarya kapasitesi (elektrikli araçlar için)
- cc: Motor hacmi (benzinli araçlar için)
- created_at: Kayıt oluşturma zaman damgası
- deleted_at: Soft delete zaman damgası (aktifse NULL)
```

### Basit Sınıf Yapısı

```
Car (temel sınıf)
  Özellikler: id, brand, model, km, year, plate_number
  Metod: show_info()

Electric (Car'dan miras alır)
  Ek: battery
  
Gas (Car'dan miras alır)
  Ek: cc
```

## Nasıl Kullanılır

### Programı Çalıştırma

```bash
python app.py
```

### Menü İşlemleri

```
1. Yeni araç ekle
2. Araç sil
3. Tüm araçları listele
4. Araç güncelle
5. Araç raporu
6. Programdan çık
```

### Araç Ekleme

1. seçeneği seçin, ardından:
- Araç tipini seçin (1 = Elektrikli, 2 = Benzinli)
- Marka, model, kilometre, yıl ve plaka numarasını girin
- Elektrikli için: batarya kapasitesini girin
- Benzinli için: motor CC'sini girin

### Araçları Görüntüleme

Tüm aktif araçları tam bilgileriyle görmek için 3. seçeneği seçin.

### Araç Güncelleme

4. seçeneği seçin, ardından:
- Güncellenecek aracın plaka numarasını girin
- Mevcut değerler köşeli parantez içinde gösterilir
- Mevcut değeri korumak için Enter'a basın veya yeni değer yazın

### Araç Silme

2. seçeneği seçin ve plaka numarasını girin. Araç zaman damgalı olarak silinmiş işaretlenir (soft delete) ancak veritabanında kalır.

### Rapor Görüntüleme

Hangi aracın en yüksek kilometre değerine sahip olduğunu görmek için 5. seçeneği seçin.

## Veri Kuralları

- Kilometre 0 veya daha büyük olmalıdır
- Yıl 1900 ile 2100 arasında olmalıdır
- Plaka numarası benzersiz olmalı ve boş olamaz
- Duplicate plakalar otomatik olarak reddedilir

## Oluşturulan Dosyalar

Programı çalıştırdığınızda şunları oluşturur:
- `asil_car_service.db` - Ana veritabanı dosyası
- `asil_car_service.db-shm` - SQLite shared memory dosyası
- `asil_car_service.db-wal` - SQLite write-ahead log dosyası

## Gereksinimler

- Python 3.x
- sqlite3 modülü (Python ile birlikte gelir)
- uuid modülü (Python ile birlikte gelir)

## Mevcut Kısıtlamalar

- Sadece soft delete uygulanmıştır (kayıtlar silinmiş işaretlenir, kaldırılmaz)
- Rapor fonksiyonu sadece bir metrik gösterir (en yüksek km)
- Kullanıcı kimlik doğrulaması yoktur
- Logging sistemi yoktur
- Servis durumu takibi yoktur (araç şu anda serviste mi değil mi)

## License

This project is licensed under the MIT License. See the LICENSE file for details.
