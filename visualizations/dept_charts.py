import matplotlib.pyplot as plt
from backend.data_access import get_department_avg_marks


def plot_department_performance():
    df = get_department_avg_marks()

    plt.figure()
    plt.bar(df["department_name"], df["avg_marks"])
    plt.xlabel("Department")
    plt.ylabel("Average Marks")
    plt.title("Department-wise Average Marks")

    return plt
