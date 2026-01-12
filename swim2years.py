import re
from datetime import datetime
import matplotlib.pyplot as plt
import numpy as np

filename = "cal260112.txt"
with open(filename, 'r') as file:
    data = file.read()
pattern = re.compile(r"(\d+)\s(\w{3,4}\s\d{4}).*\w{3}\s.*\nSwim:[\s]*(\d+)[\s]*lengths.*")
# pattern = re.compile(r'https:\S+tawk.to\S+conversations\?token=[\S]+(?="\s)')
occurrences = pattern.findall(data)
print(f"Found {len(occurrences)} occurrences")
lengths_total = 0
lengths_total2 = 0
xpoints = []
xpoints2 = []
ypoints=[]
ypoints2=[]
for day, monthyear, lengths in occurrences:
    monthyear = monthyear.replace("Sept", "Sep")
    fulldate = f"{day} {monthyear}"
    # print(f"date:{fulldate}, lengths:{lengths}")

    swimdate = datetime.strptime(fulldate, "%d %b %Y").date()
    if swimdate.year==2025:
        lengths_total+=int(lengths)

        day_of_year = swimdate.timetuple().tm_yday
        print(f"day:{day_of_year}, lengths:{lengths_total}")
        ypoints.append([lengths_total])
        xpoints.append([day_of_year/7])

    elif swimdate.year==2026:
        lengths_total2+=int(lengths)

        day_of_year = swimdate.timetuple().tm_yday
        print(f"day:{day_of_year}, lengths:{lengths_total}")
        ypoints2.append([lengths_total2])
        xpoints2.append([day_of_year/7])

print(xpoints)
print(ypoints)
print(ypoints2)
#xpoints2 = np.array([0,52])
#ypoints2 = np.array([0, 2025])

plt.plot(xpoints, ypoints)
plt.plot(xpoints2, ypoints2)

plt.xlabel("Weeks")
plt.ylabel("Lengths of 25m pool I actually swam")
ax = plt.gca()
ax.set_xlim([0, 52])
ax.set_ylim([0, 3000])


plt.legend(["2025 me", "2026 me"], loc="lower right")

plt.show()
