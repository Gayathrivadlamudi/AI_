# labels → text that appears on each slice

# sizes → determines how big each slice is
# autopct='%1.1f%%' → automatically shows percentage on each slice

# %1.1f → one digit before decimal, one digit after decimal

# %% → literally adds the % sign

# So slice “A” will show 40.0% on the chart

# startangle=90 → rotates the pie chart so that the first slice starts at the top (12 o’clock position) instead of the right-hand side.
import matplotlib.pyplot as mlt
labels=['a','b','c']
sizes=[35,35,30]
mlt.pie(sizes,labels=labels,autopct='1.1f%%',startangle=45)
mlt.title("pie chart")
mlt.show()