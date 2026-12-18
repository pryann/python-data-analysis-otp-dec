from turtle import color

from matplotlib import pyplot as plt
from snippets import ages_x, js_dev_y, py_dev_y, dev_y

plt.plot(ages_x, js_dev_y, color="#EEEE00", label="JS devs")
plt.plot(ages_x, py_dev_y, color="#6655EE", label="Python dev")
plt.plot(ages_x, dev_y, color="#000000", marker="o", linewidth="2", linestyle="--", label="All devs")
plt.xlabel("Ages")
plt.ylabel("Salary")
plt.title("Median salary (USD) by age")
plt.grid()
plt.legend()
plt.tight_layout()
plt.savefig("plot.svg")
plt.show()
