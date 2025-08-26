
#The mean of 40 numbers is 38. 
# Later on, I detected that I misread the number 56 as 36. 
# Find the correct mean of given numbers.

mean = 38

number_count = 40

Initial_sum = mean * number_count

future_sum = (Initial_sum - 36) + 56

new_mean = future_sum/number_count

print(new_mean)