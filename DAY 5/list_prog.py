#create a sequence with some missing values
sequence = [1, None, 3, 4, None, 6, 7, 8, None, 10]
print("Display Sequence", sequence)
#Fill in missing values
#Replace non with 0

filled_sequence = []
for num in sequence:
  if num is None: #if the value is missing
    filled_sequence.append(0) #replace with 0
  else:
    filled_sequence.append(num) #keep the original value
print("After filling the Missing Values:", filled_sequence)

#remove certain numbers from the sequence
#lets say we want to remove 4 and 7
numbers_to_remove = [4, 7]
cleaned_sequence = []
for num in filled_sequence:
  if num not in numbers_to_remove:
    cleaned_sequence.append(num)
print("After Removing Certain Numbers:", cleaned_sequence)

#add additional values to enhance the sequence
#lets add [99, 100, 101] at the end
extra_values = [99, 100, 101]
enhanced_sequence = cleaned_sequence + extra_values
print("Final Enhanced Sequence", enhanced_sequence) 