# Create the two sets of two guest lists
set1 = {'A', 'B', 'C', 'D', 'E'}
set2 = {'B', 'D', 'V', 'X', 'Y', 'Z'}

# Find union of two sets (all unique guests from both lists)
union = set1.union(set2)

# Convert set into list to make it indexable/printable
total_guests = list(union)

# Print total number of unique guests
print("Total guests to be invited in party are:", len(total_guests))

# Print the guest list
print("Guest List:", total_guests)
