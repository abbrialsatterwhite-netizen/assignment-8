# Module 8 Assignment: Data Lookup with Dictionaries & Basic Aggregation
# GlobalTech Solutions Customer Management System

# Welcome message
print("=" * 60)
print("GLOBALTECH SOLUTIONS - CUSTOMER MANAGEMENT SYSTEM")
print("=" * 60)

# TODO 1: Create a dictionary of service categories and hourly rates
services = {
    "flooring": 200,
    "tileing": 230,
    "painting": 120,
    "carpeting": 150,
    "fireplace installation": 400
}

# TODO 2: Create customer dictionaries
customer1 = {
    "company_name": "redsparks",
    "contact_person": "diana leathers",
    "email": "redsparks@website.com",
    "phone": "9042267713"
}

customer2 = {
    "company_name": "companycompany",
    "contact_person": "ba da",
    "email": "companycompany@website.com",
    "phone": "8702269913"
}

customer3 = {
    "company_name": "parkers",
    "contact_person": "john joe",
    "email": "parkers@website.com",
    "phone": "7724257714"
}

customer4 = {
    "company_name": "greatvalue",
    "contact_person": "fran sinatra",
    "email": "greatvalue@website.com",
    "phone": "6409886768"
}

# TODO 3: Create a master customers dictionary
customers = {
    "C001": customer1,
    "C002": customer2,
    "C003": customer3,
    "C004": customer4
}

# TODO 4: Display all customers
print("\nAll Customers:")
print("-" * 60)
for customer_id, customer_info in customers.items():
    print(customer_id, customer_info)

# TODO 5: Look up specific customers
c002_info = customers.get("C002", "Customer not found")
print("\nC002 info:", c002_info)

c003_contact = customers.get("C003", {}).get("contact_person", "Contact not found")
print("C003 contact person:", c003_contact)

c999_info = customers.get("C999", "Customer not found")
print("C999 info:", c999_info)

# TODO 6: Update customer information
# - Change customer C001's phone number
# - Add a new field "industry" to customer C002
# - Display the updated customer information
print("\nUpdating Customer Information:")
print("-" * 60)

customers["C001"]["phone"] = "9043356789"
customers["C002"]["industry"] = "farming"

print("Updated C001:", customers["C001"])
print("Updated C002:", customers["C002"])

# TODO 7: Create project dictionaries for each customer
print("\nProject Information:")
print("-" * 60)

project1 = {
    "name": "Kitchen Remodel",
    "service": "flooring",
    "hours": 25,
    "budget": 5000
}

project2 = {
    "name": "Living Room Paint Job",
    "service": "painting",
    "hours": 12,
    "budget": 1800
}

project3 = {
    "name": "Bathroom Tile Upgrade",
    "service": "tileing",
    "hours": 18,
    "budget": 3200
}

project4 = {
    "name": "Bedroom Carpet Install",
    "service": "carpeting",
    "hours": 10,
    "budget": 1500
}

projects = {
    "C001": [project1],
    "C002": [project3],
    "C003": [project4],
    "C004": [project2]
}

for customer_id, customer_projects in projects.items():
    print(customer_id, customer_projects)

# TODO 8: Calculate project costs
print("\nProject Cost Calculations:")
print("-" * 60)

for customer_id, customer_projects in projects.items():
    for project in customer_projects:
        service_name = project["service"]
        hours = project["hours"]
        hourly_rate = services[service_name]
        cost = hourly_rate * hours
        print(f"{customer_id} - {project['name']} ({service_name}) Cost: {cost}")

# TODO 9: Customer statistics using dictionary methods
print("\nCustomer Statistics:")
print("-" * 60)

print("Customer IDs:", list(customers.keys()))
print("Customer companies:", [customer["company_name"] for customer in customers.values()])
print("Total customers:", len(customers))

# TODO 10: Service usage analysis
print("\nService Usage Analysis:")
print("-" * 60)

service_counts = {}
for c_id in projects.keys():
    for proj in projects[c_id]:
        serv = proj["service"]
        service_counts[serv] = service_counts.get(serv, 0) + 1

print(service_counts)

# TODO 11: Financial aggregations
print("\nFinancial Summary:")
print("-" * 60)

total_hours = 0
total_budget = 0
project_count = 0
max_budget = None
min_budget = None

for c_id in projects:
    for p in projects[c_id]:
        total_hours += p["hours"]
        total_budget += p["budget"]
        project_count += 1

        if max_budget is None or p["budget"] > max_budget["budget"]:
            max_project = p

        if min_budget is None or p["budget"] < min_budget["budget"]:
            min_budget = p

avg_budget = total_budget / project_count if project_count > 0 else 0

print(f"Total hours: {total_hours}")
print(f"Total budget: {total_budget}")
print(f"Average project budget: {avg_budget}")
print(f"Most expensive project: {max_budget}")
print(f"Least expensive project: {min_budget}")

# TODO 12: Customer summary report
print("\nCustomer Summary Report:")
print("-" * 60)

for customer_id, customer_info in customers.items():
    customer_projects = projects.get(customer_id, [])
    total_customer_hours = 0
    total_customer_budget = 0

    for project in customer_projects:
        total_customer_hours += project["hours"]
        total_customer_budget += project["budget"]

    print(f"{customer_id}: {customer_info}")
    print(f"  Number of projects: {len(customer_projects)}")
    print(f"  Total hours: {total_customer_hours}")
    print(f"  Total budget: {total_customer_budget}")
    print()

# TODO 13: Create rate adjustments using dictionary comprehension
print("\nAdjusted Service Rates (10% increase):")
print("-" * 60)

adjusted_rates = {service: rate * 1.1 for service, rate in services.items()}
print(adjusted_rates)

# TODO 14: Filter customers using dictionary comprehension
print("\nActive Customers (with projects):")
print("-" * 60)

active_customers = {
    customer_id: customer_info
    for customer_id, customer_info in customers.items()
    if len(projects.get(customer_id, [])) > 0
}
print(active_customers)

# TODO 15: Create project summaries using dictionary comprehension
print("\nCustomer Budget Totals:")
print("-" * 60)

customer_budgets = {
    customer_id: sum(project["budget"] for project in customer_projects)
    for customer_id, customer_projects in projects.items()
}
print(customer_budgets)

# TODO 16: Service pricing tiers using dictionary comprehension
print("\nService Pricing Tiers:")
print("-" * 60)

service_tiers = {
    service: "Premium" if rate >= 200 else "Standard" if rate >= 100 else "Basic"
    for service, rate in services.items()
}
print(service_tiers)

# TODO 17: Customer validation function
def validate_customer(customer_dict):
    required_fields = ["company_name", "contact_person", "email", "phone"]
    for field in required_fields:
        if field not in customer_dict or customer_dict[field] == "":
            return False
    return True

print("\nCustomer Validation:")
print("-" * 60)

for customer_id, customer_info in customers.items():
    print(f"{customer_id}: {validate_customer(customer_info)}")

# TODO 18: Project status tracking with loops and conditionals
print("\nProject Status Summary:")
print("-" * 60)

# Add status field manually
project1["status"] = "active"
project2["status"] = "completed"
project3["status"] = "pending"
project4["status"] = "active"

status_counts = {}

for customer_projects in projects.values():
    for project in customer_projects:
        status = project["status"]
        status_counts[status] = status_counts.get(status, 0) + 1

print(status_counts)

# TODO 19: Budget analysis function with aggregation
def analyze_customer_budgets(projects_dict):
    budget_analysis = {}

    for customer_id, customer_projects in projects_dict.items():
        total = 0
        count = len(customer_projects)

        for project in customer_projects:
            total += project["budget"]

        average = total / count if count > 0 else 0

        budget_analysis[customer_id] = {
            "total": total,
            "average": average,
            "count": count
        }

    return budget_analysis

print("\nDetailed Budget Analysis:")
print("-" * 60)

budget_stats = analyze_customer_budgets(projects)
print(budget_stats)

# TODO 20: Service recommendation system
def recommend_services(customer_id, customers, projects, services):
    if customer_id not in customers:
        return ["Customer not found"]

    customer_projects = projects.get(customer_id, [])
    used_services = []

    total_budget = 0
    for project in customer_projects:
        used_services.append(project["service"])
        total_budget += project["budget"]

    avg_budget = total_budget / len(customer_projects) if len(customer_projects) > 0 else 0

    recommendations = []
    for service, rate in services.items():
        if service not in used_services:
            if len(customer_projects) == 0:
                recommendations.append(service)
            elif rate * 10 <= avg_budget:   # simple budget-range rule
                recommendations.append(service)

    return recommendations

print("\nService Recommendations:")
print("-" * 60)

for customer_id in customers.keys():
    recs = recommend_services(customer_id, customers, projects, services)
    print(f"{customer_id}: {recs}")

# Add your code here