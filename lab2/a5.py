scores = [85, 92, 78, 90, 88, 95, 87]

print("Max:", max(scores))               
print("Min:", min(scores))               
print("Average:", sum(scores) / len(scores))  

print("Ascending:",  sorted(scores))

print("Descending:", sorted(scores, reverse=True))


above_90 = sum(1 for s in scores if s > 90)
print("Scores above 90:", above_90)       # 2

import datetime
now = datetime.datetime.now()
print("Current date and time:")
print(now.strftime("%Y-%m-%d %H:%M:%S"))

dt_string = now.strftime("%Y-%m-%d %H:%M:%S.%f")

parts = dt_string.replace(':', '-').replace(' ')('-').split('-')
print(parts)