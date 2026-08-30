
jobs = []

while True:
    print("\n--- JOB TRACKER ---")
    print("1. Add New Job")
    print("2. View All Jobs")
    print("3. Exit")
    
    choice = input("Choose 1/2/3: ")

    if choice == "1":
        company = input("Company Name: ")
        role = input("Role: ")
        date = input("Applied Date: ")
        status = "Applied"
        job = {"company": company, "role": role, "date": date, "status": status}
        jobs.append(job)
        print("✅ Job Added!")

    elif choice == "2":
        if len(jobs) == 0:
            print("No jobs yet!")
        else:
            print("\nYour Applications:")
            num = 1
            for j in jobs:
                print(f"{num}. {j['company']} - {j['role']} ({j['status']}) on {j['date']}")
                num = num + 1

    elif choice == "3":
        print("Bye Anusha! Good Luck for Jobs! 💖")
        break

    else:
        print("Wrong choice, try again")
