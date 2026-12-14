# Worksheet 2 - Session 3 - Case 1: Lists Basic, sorted(), reverse(), sort()

# 1. Original list (NOT in alphabetical order)
courses = [
    "Introduction to Programming",
    "Calculus I",
    "Data Structures and Algorithms",
    "Linear Algebra",
    "Physics I",
    "Chemistry I",
    "Biology I",
    "Microeconomics",
    "Psychology I",
    "Discrete Mathematics",
]
print("1. Original list (unsorted):")
print(courses)
print("-" * 50)


# 2. Temporary sorting using sorted() (original list stays unchanged)
print("2a. Temporary alphabetical sort using sorted():")
print(sorted(courses))
print("verify original list is unchanged:")
print(courses)

print("\n2b. Temporary reverse alphabetical sort using sorted(reverse=True):")
print(sorted(courses, reverse=True))
print("Verify original list is still unchanged:")
print(courses)
print("-" * 50)


# 3. Reversing list order permanently using reverse()
courses.reverse()
print("3a. After first reverse():")
print(courses)

courses.reverse()
print("3b. After second reverse() (back to original order):")
print(courses)
print("-" * 50)


# 4. Permanent sorting using sort()
courses.sort()
print("4a. Permanently sorted alphabetically with sort():")
print(courses)

courses.sort(reverse=True)
print("4b. Permanently sorted reverse alphabetically with sort(reverse=True):")
print(courses)