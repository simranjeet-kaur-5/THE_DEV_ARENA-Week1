def remove_duplicates(data):
    return list(set(data))

def filter_data(data, threshold):
    return [item for item in data if item > threshold]

dirty_data = [5, 3, 1, 2, 3, 4, 5, 1]
cleaned_data = remove_duplicates(dirty_data)
filtered_data = filter_data(cleaned_data, 2)

print("Cleaned Data:", cleaned_data)
print("Filtered Data (greater than 2):", filtered_data)
