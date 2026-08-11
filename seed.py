import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from school.models import Student, Teacher

students_data = [
    {
        "first_name": "Shrabon", "last_name": "Biswas", "student_id": "23103039",
        "email": "shrabon.biswas@univ.edu", "phone_number": "+880 1711-234567",
        "department": "Computer Science & Engineering", "date_of_birth": "2002-04-12",
        "gender": "Male", "address": "12/A Green Road, Dhanmondi, Dhaka", "cgpa": 3.85,
        "semester": "6th", "admission_year": 2022, "blood_group": "A+",
        "guardian_name": "Subhash Biswas", "guardian_phone": "+880 1819-112233"
    },
    {
        "first_name": "Shrabon", "last_name": "Chowdhury", "student_id": "23001",
        "email": "shrabon.c@univ.edu", "phone_number": "+880 1712-345678",
        "department": "Computer Science & Engineering", "date_of_birth": "2001-08-25",
        "gender": "Male", "address": "45 Park Street, Uttara, Dhaka", "cgpa": 3.65,
        "semester": "7th", "admission_year": 2021, "blood_group": "B+",
        "guardian_name": "Kamal Chowdhury", "guardian_phone": "+880 1819-223344"
    },
    {
        "first_name": "Rahim", "last_name": "Uddin", "student_id": "23002",
        "email": "rahim.uddin@univ.edu", "phone_number": "+880 1713-456789",
        "department": "Computer Science & Engineering", "date_of_birth": "2003-01-15",
        "gender": "Male", "address": "78 Gulshan Avenue, Dhaka", "cgpa": 3.90,
        "semester": "4th", "admission_year": 2023, "blood_group": "O+",
        "guardian_name": "Rafiq Uddin", "guardian_phone": "+880 1819-334455"
    },
    {
        "first_name": "Karim", "last_name": "Hassan", "student_id": "23003",
        "email": "karim.hassan@univ.edu", "phone_number": "+880 1714-567890",
        "department": "Electrical & Electronic Engineering", "date_of_birth": "2002-11-05",
        "gender": "Male", "address": "12 Mirpur Road, Dhaka", "cgpa": 3.45,
        "semester": "5th", "admission_year": 2022, "blood_group": "AB+",
        "guardian_name": "Anowar Hassan", "guardian_phone": "+880 1819-445566"
    },
    {
        "first_name": "Hasan", "last_name": "Mahmud", "student_id": "23004",
        "email": "hasan.mahmud@univ.edu", "phone_number": "+880 1715-678901",
        "department": "Business Administration", "date_of_birth": "2004-03-22",
        "gender": "Male", "address": "90 Banani, Dhaka", "cgpa": 3.70,
        "semester": "2nd", "admission_year": 2024, "blood_group": "A-",
        "guardian_name": "Tariq Mahmud", "guardian_phone": "+880 1819-556677"
    },
    {
        "first_name": "Sakib", "last_name": "Al-Hasan", "student_id": "23005",
        "email": "sakib.alhasan@univ.edu", "phone_number": "+880 1716-789012",
        "department": "Computer Science & Engineering", "date_of_birth": "2002-09-18",
        "gender": "Male", "address": "33 Mohakhali, Dhaka", "cgpa": 3.95,
        "semester": "6th", "admission_year": 2022, "blood_group": "O-",
        "guardian_name": "Khandakar Al-Hasan", "guardian_phone": "+880 1819-667788"
    },
    {
        "first_name": "Nabil", "last_name": "Rahman", "student_id": "23006",
        "email": "nabil.rahman@univ.edu", "phone_number": "+880 1717-890123",
        "department": "Electrical & Electronic Engineering", "date_of_birth": "2001-06-30",
        "gender": "Male", "address": "15 Lalmatia, Dhaka", "cgpa": 3.30,
        "semester": "8th", "admission_year": 2021, "blood_group": "B-",
        "guardian_name": "Shafiqur Rahman", "guardian_phone": "+880 1819-778899"
    },
    {
        "first_name": "Tanvir", "last_name": "Ahmed", "student_id": "23007",
        "email": "tanvir.ahmed@univ.edu", "phone_number": "+880 1718-901234",
        "department": "Computer Science & Engineering", "date_of_birth": "2003-12-10",
        "gender": "Male", "address": "62 Bashundhara R/A, Dhaka", "cgpa": 3.80,
        "semester": "3rd", "admission_year": 2023, "blood_group": "A+",
        "guardian_name": "Mustafizur Ahmed", "guardian_phone": "+880 1819-889900"
    },
    {
        "first_name": "Fahim", "last_name": "Miah", "student_id": "23008",
        "email": "fahim.miah@univ.edu", "phone_number": "+880 1719-012345",
        "department": "Business Administration", "date_of_birth": "2004-02-14",
        "gender": "Male", "address": "21 Shyamoli, Dhaka", "cgpa": 3.55,
        "semester": "1st", "admission_year": 2024, "blood_group": "O+",
        "guardian_name": "Jahir Miah", "guardian_phone": "+880 1819-990011"
    },
    {
        "first_name": "Rafi", "last_name": "Islam", "student_id": "23009",
        "email": "rafi.islam@univ.edu", "phone_number": "+880 1720-123456",
        "department": "Computer Science & Engineering", "date_of_birth": "2002-07-04",
        "gender": "Male", "address": "88 Badda, Dhaka", "cgpa": 3.60,
        "semester": "5th", "admission_year": 2022, "blood_group": "AB-",
        "guardian_name": "Nazrul Islam", "guardian_phone": "+880 1820-112233"
    },
    {
        "first_name": "Imran", "last_name": "Khan", "student_id": "23010",
        "email": "imran.khan@univ.edu", "phone_number": "+880 1721-234567",
        "department": "Electrical & Electronic Engineering", "date_of_birth": "2003-05-20",
        "gender": "Male", "address": "54 Khilgaon, Dhaka", "cgpa": 3.40,
        "semester": "4th", "admission_year": 2023, "blood_group": "B+",
        "guardian_name": "Shah Alam Khan", "guardian_phone": "+880 1820-223344"
    },
    {
        "first_name": "Adnan", "last_name": "Siddique", "student_id": "23011",
        "email": "adnan.siddique@univ.edu", "phone_number": "+880 1722-345678",
        "department": "Computer Science & Engineering", "date_of_birth": "2001-10-12",
        "gender": "Male", "address": "101 Malibagh, Dhaka", "cgpa": 3.88,
        "semester": "7th", "admission_year": 2021, "blood_group": "A+",
        "guardian_name": "Rashid Siddique", "guardian_phone": "+880 1820-334455"
    },
    {
        "first_name": "Jahid", "last_name": "Hossain", "student_id": "23012",
        "email": "jahid.hossain@univ.edu", "phone_number": "+880 1723-456789",
        "department": "Business Administration", "date_of_birth": "2002-03-30",
        "gender": "Male", "address": "37 Segunbagicha, Dhaka", "cgpa": 3.50,
        "semester": "5th", "admission_year": 2022, "blood_group": "O+",
        "guardian_name": "Delwar Hossain", "guardian_phone": "+880 1820-445566"
    },
    {
        "first_name": "Nayeem", "last_name": "Kabir", "student_id": "23013",
        "email": "nayeem.kabir@univ.edu", "phone_number": "+880 1724-567890",
        "department": "Computer Science & Engineering", "date_of_birth": "2004-01-08",
        "gender": "Male", "address": "77 Rampura, Dhaka", "cgpa": 3.75,
        "semester": "2nd", "admission_year": 2024, "blood_group": "A-",
        "guardian_name": "Humayun Kabir", "guardian_phone": "+880 1820-556677"
    },
    {
        "first_name": "Siam", "last_name": "Roy", "student_id": "23014",
        "email": "siam.roy@univ.edu", "phone_number": "+880 1725-678901",
        "department": "Electrical & Electronic Engineering", "date_of_birth": "2003-09-14",
        "gender": "Male", "address": "29 Tejgong, Dhaka", "cgpa": 3.62,
        "semester": "3rd", "admission_year": 2023, "blood_group": "B+",
        "guardian_name": "Prabir Roy", "guardian_phone": "+880 1820-667788"
    },
    {
        "first_name": "Arif", "last_name": "Saha", "student_id": "23015",
        "email": "arif.saha@univ.edu", "phone_number": "+880 1726-789012",
        "department": "Computer Science & Engineering", "date_of_birth": "2002-02-19",
        "gender": "Male", "address": "14 Niketan, Dhaka", "cgpa": 3.82,
        "semester": "6th", "admission_year": 2022, "blood_group": "O+",
        "guardian_name": "Narayan Saha", "guardian_phone": "+880 1820-778899"
    },
    {
        "first_name": "Mehedi", "last_name": "Hasan", "student_id": "23016",
        "email": "mehedi.hasan@univ.edu", "phone_number": "+880 1727-890123",
        "department": "Business Administration", "date_of_birth": "2001-12-25",
        "gender": "Male", "address": "40 Azimpur, Dhaka", "cgpa": 3.28,
        "semester": "8th", "admission_year": 2021, "blood_group": "AB+",
        "guardian_name": "Lutfor Rahman", "guardian_phone": "+880 1820-889900"
    },
    {
        "first_name": "Sohan", "last_name": "Bhowmik", "student_id": "23017",
        "email": "sohan.bhowmik@univ.edu", "phone_number": "+880 1728-901234",
        "department": "Computer Science & Engineering", "date_of_birth": "2003-04-03",
        "gender": "Male", "address": "66 Agargaon, Dhaka", "cgpa": 3.91,
        "semester": "4th", "admission_year": 2023, "blood_group": "A+",
        "guardian_name": "Subir Bhowmik", "guardian_phone": "+880 1820-990011"
    },
    {
        "first_name": "Tamim", "last_name": "Iqbal", "student_id": "23018",
        "email": "tamim.iqbal@univ.edu", "phone_number": "+880 1729-012345",
        "department": "Electrical & Electronic Engineering", "date_of_birth": "2004-06-16",
        "gender": "Male", "address": "83 Baridhara, Dhaka", "cgpa": 3.68,
        "semester": "1st", "admission_year": 2024, "blood_group": "O-",
        "guardian_name": "Iqbal Khan", "guardian_phone": "+880 1821-112233"
    },
    {
        "first_name": "Rahat", "last_name": "Akter", "student_id": "23019",
        "email": "rahat.akter@univ.edu", "phone_number": "+880 1730-123456",
        "department": "Computer Science & Engineering", "date_of_birth": "2002-10-28",
        "gender": "Male", "address": "51 Farmgate, Dhaka", "cgpa": 3.73,
        "semester": "5th", "admission_year": 2022, "blood_group": "B+",
        "guardian_name": "Mobarak Hossain", "guardian_phone": "+880 1821-223344"
    },
    {
        "first_name": "Faisal", "last_name": "Alam", "student_id": "23020",
        "email": "faisal.alam@univ.edu", "phone_number": "+880 1731-234567",
        "department": "Business Administration", "date_of_birth": "2003-08-11",
        "gender": "Male", "address": "19 Cantonment, Dhaka", "cgpa": 3.58,
        "semester": "3rd", "admission_year": 2023, "blood_group": "A-",
        "guardian_name": "Badrul Alam", "guardian_phone": "+880 1821-334455"
    }
]

teachers_data = [
    {
        "first_name": "Jabunessa", "last_name": "Sara", "teacher_id": "1215630",
        "email": "sara.jabunessa@univ.edu", "phone_number": "+880 1812-100001",
        "department": "Computer Science & Engineering", "designation": "Associate Professor",
        "specialization": "Artificial Intelligence & Machine Learning", "joining_date": "2016-08-15",
        "gender": "Female", "office_room": "Academic Bldg-1, Room 402", "salary": 95000.00,
        "address": "Banani DOHS, Dhaka"
    },
    {
        "first_name": "Mahbubur", "last_name": "Rahman", "teacher_id": "1215631",
        "email": "mahbubur.rahman@univ.edu", "phone_number": "+880 1812-100002",
        "department": "Computer Science & Engineering", "designation": "Professor",
        "specialization": "Distributed Systems & Cloud Computing", "joining_date": "2010-01-10",
        "gender": "Male", "office_room": "Academic Bldg-1, Room 501", "salary": 135000.00,
        "address": "Uttara Sector-4, Dhaka"
    },
    {
        "first_name": "Farhana", "last_name": "Yasmin", "teacher_id": "1215632",
        "email": "farhana.yasmin@univ.edu", "phone_number": "+880 1812-100003",
        "department": "Electrical & Electronic Engineering", "designation": "Assistant Professor",
        "specialization": "VLSI Design & Semiconductor Devices", "joining_date": "2018-09-01",
        "gender": "Female", "office_room": "Engineering Bldg, Room 304", "salary": 78000.00,
        "address": "Dhanmondi Rd 27, Dhaka"
    },
    {
        "first_name": "Tanvir", "last_name": "Hasan", "teacher_id": "1215633",
        "email": "tanvir.hasan@univ.edu", "phone_number": "+880 1812-100004",
        "department": "Computer Science & Engineering", "designation": "Lecturer",
        "specialization": "Cybersecurity & Cryptography", "joining_date": "2022-02-15",
        "gender": "Male", "office_room": "Academic Bldg-1, Room 215", "salary": 58000.00,
        "address": "Mirpur DOHS, Dhaka"
    },
    {
        "first_name": "Nasrin", "last_name": "Sultana", "teacher_id": "1215634",
        "email": "nasrin.sultana@univ.edu", "phone_number": "+880 1812-100005",
        "department": "Business Administration", "designation": "Associate Professor",
        "specialization": "Corporate Finance & Investment", "joining_date": "2015-04-20",
        "gender": "Female", "office_room": "Business Bldg, Room 410", "salary": 92000.00,
        "address": "Gulshan 2, Dhaka"
    },
    {
        "first_name": "Kazi", "last_name": "Ziaur Rahman", "teacher_id": "1215635",
        "email": "kazi.ziaur@univ.edu", "phone_number": "+880 1812-100006",
        "department": "Computer Science & Engineering", "designation": "Professor",
        "specialization": "Database Architecture & Big Data", "joining_date": "2008-06-01",
        "gender": "Male", "office_room": "Academic Bldg-1, Room 505", "salary": 140000.00,
        "address": "Baridhara DOHS, Dhaka"
    },
    {
        "first_name": "Shaila", "last_name": "Sharmin", "teacher_id": "1215636",
        "email": "shaila.sharmin@univ.edu", "phone_number": "+880 1812-100007",
        "department": "Electrical & Electronic Engineering", "designation": "Lecturer",
        "specialization": "Telecommunication & Signal Processing", "joining_date": "2023-01-05",
        "gender": "Female", "office_room": "Engineering Bldg, Room 202", "salary": 55000.00,
        "address": "Lalmatia, Dhaka"
    },
    {
        "first_name": "Tariqul", "last_name": "Islam", "teacher_id": "1215637",
        "email": "tariqul.islam@univ.edu", "phone_number": "+880 1812-100008",
        "department": "Software Engineering", "designation": "Assistant Professor",
        "specialization": "Agile Development & DevOps", "joining_date": "2019-11-12",
        "gender": "Male", "office_room": "IT Complex, Room 308", "salary": 80000.00,
        "address": "Bashundhara R/A, Dhaka"
    },
    {
        "first_name": "Rumana", "last_name": "Akter", "teacher_id": "1215638",
        "email": "rumana.akter@univ.edu", "phone_number": "+880 1812-100009",
        "department": "Business Administration", "designation": "Lecturer",
        "specialization": "Marketing & Consumer Behavior", "joining_date": "2022-07-01",
        "gender": "Female", "office_room": "Business Bldg, Room 205", "salary": 56000.00,
        "address": "Mohakhali DOHS, Dhaka"
    },
    {
        "first_name": "Asif", "last_name": "Iqbal", "teacher_id": "1215639",
        "email": "asif.iqbal@univ.edu", "phone_number": "+880 1812-100010",
        "department": "Computer Science & Engineering", "designation": "Associate Professor",
        "specialization": "Computer Vision & Pattern Recognition", "joining_date": "2017-03-25",
        "gender": "Male", "office_room": "Academic Bldg-1, Room 412", "salary": 98000.00,
        "address": "Niketan, Dhaka"
    },
    {
        "first_name": "Nusrat", "last_name": "Jahan", "teacher_id": "1215640",
        "email": "nusrat.jahan@univ.edu", "phone_number": "+880 1812-100011",
        "department": "Software Engineering", "designation": "Lecturer",
        "specialization": "Human Computer Interaction & UI/UX", "joining_date": "2023-03-10",
        "gender": "Female", "office_room": "IT Complex, Room 210", "salary": 54000.00,
        "address": "Dhanmondi, Dhaka"
    },
    {
        "first_name": "Siddiqur", "last_name": "Rahman", "teacher_id": "1215641",
        "email": "siddiqur.rahman@univ.edu", "phone_number": "+880 1812-100012",
        "department": "Electrical & Electronic Engineering", "designation": "Professor",
        "specialization": "Power Systems & Renewable Energy", "joining_date": "2006-05-15",
        "gender": "Male", "office_room": "Engineering Bldg, Room 502", "salary": 145000.00,
        "address": "Mirpur-10, Dhaka"
    },
    {
        "first_name": "Nadia", "last_name": "Hossain", "teacher_id": "1215642",
        "email": "nadia.hossain@univ.edu", "phone_number": "+880 1812-100013",
        "department": "Computer Science & Engineering", "designation": "Assistant Professor",
        "specialization": "Bioinformatics & Computational Biology", "joining_date": "2020-01-15",
        "gender": "Female", "office_room": "Academic Bldg-1, Room 318", "salary": 76000.00,
        "address": "Uttara Sector-7, Dhaka"
    },
    {
        "first_name": "Maksudul", "last_name": "Alam", "teacher_id": "1215643",
        "email": "maksudul.alam@univ.edu", "phone_number": "+880 1812-100014",
        "department": "Civil Engineering", "designation": "Professor",
        "specialization": "Structural Engineering & Geotechnics", "joining_date": "2009-08-20",
        "gender": "Male", "office_room": "Civil Bldg, Room 401", "salary": 138000.00,
        "address": "Eskaton, Dhaka"
    },
    {
        "first_name": "Mehnaz", "last_name": "Chowdhury", "teacher_id": "1215644",
        "email": "mehnaz.chowdhury@univ.edu", "phone_number": "+880 1812-100015",
        "department": "Business Administration", "designation": "Assistant Professor",
        "specialization": "Human Resource Management", "joining_date": "2021-05-10",
        "gender": "Female", "office_room": "Business Bldg, Room 312", "salary": 74000.00,
        "address": "Banani, Dhaka"
    },
    {
        "first_name": "Ziaul", "last_name": "Haque", "teacher_id": "1215645",
        "email": "ziaul.haque@univ.edu", "phone_number": "+880 1812-100016",
        "department": "Civil Engineering", "designation": "Associate Professor",
        "specialization": "Environmental & Water Resources Engineering", "joining_date": "2014-10-01",
        "gender": "Male", "office_room": "Civil Bldg, Room 305", "salary": 96000.00,
        "address": "Tejgaon, Dhaka"
    },
    {
        "first_name": "Rehana", "last_name": "Parveen", "teacher_id": "1215646",
        "email": "rehana.parveen@univ.edu", "phone_number": "+880 1812-100017",
        "department": "Computer Science & Engineering", "designation": "Lecturer",
        "specialization": "Natural Language Processing", "joining_date": "2023-08-01",
        "gender": "Female", "office_room": "Academic Bldg-1, Room 220", "salary": 57000.00,
        "address": "Shyamoli, Dhaka"
    },
    {
        "first_name": "Mustafizur", "last_name": "Rahman", "teacher_id": "1215647",
        "email": "mustafizur.r@univ.edu", "phone_number": "+880 1812-100018",
        "department": "Electrical & Electronic Engineering", "designation": "Assistant Professor",
        "specialization": "Robotics & Control Systems", "joining_date": "2020-09-15",
        "gender": "Male", "office_room": "Engineering Bldg, Room 310", "salary": 77000.00,
        "address": "Mirpur-2, Dhaka"
    },
    {
        "first_name": "Sabrina", "last_name": "Siddika", "teacher_id": "1215648",
        "email": "sabrina.siddika@univ.edu", "phone_number": "+880 1812-100019",
        "department": "Software Engineering", "designation": "Associate Professor",
        "specialization": "Software Testing & Quality Assurance", "joining_date": "2016-02-01",
        "gender": "Female", "office_room": "IT Complex, Room 405", "salary": 94000.00,
        "address": "Badda, Dhaka"
    },
    {
        "first_name": "Anwar", "last_name": "Hossain", "teacher_id": "1215649",
        "email": "anwar.hossain@univ.edu", "phone_number": "+880 1812-100020",
        "department": "Civil Engineering", "designation": "Lecturer",
        "specialization": "Transportation Engineering", "joining_date": "2024-01-10",
        "gender": "Male", "office_room": "Civil Bldg, Room 204", "salary": 55000.00,
        "address": "Khilgaon, Dhaka"
    }
]

print("Updating / inserting students...")
for data in students_data:
    Student.objects.update_or_create(
        student_id=data["student_id"],
        defaults=data
    )

print("Updating / inserting teachers...")
for data in teachers_data:
    Teacher.objects.update_or_create(
        teacher_id=data["teacher_id"],
        defaults=data
    )

print(f"Done. Students count: {Student.objects.count()}, Teachers count: {Teacher.objects.count()}")
