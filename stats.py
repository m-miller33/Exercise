import csv
import matplotlib.pyplot as plt

def average(ls):
    return sum(ls) / len(ls)

def prop_above(ls):
    avg = average(ls)
    count_above = sum(1 for x in ls if x > avg)
    return count_above / len(ls)

def median(ls):
    sorted_ls = sorted(ls)
    n = len(sorted_ls)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_ls[mid - 1] + sorted_ls[mid]) / 2
    else:
        return sorted_ls[mid]

def make_histogram(ls):
    plt.hist(ls, bins=10, edgecolor='black')
    plt.title("Histogram of Exercise Hours")
    plt.xlabel("Hours of Exercise")
    plt.ylabel("Frequency")
    plt.show()

def main():
    filename = "StudentExercise.csv"
    hours = []

    with open(filename, newline='') as f:
        reader = csv.reader(f)
        
        next(reader) 
        for row in reader:
            if len(row) > 0:
                hr = row[0].strip()
                if hr != '':                
                    hours.append(float(hr))

    make_histogram(hours)

    avg = average(hours)
    prop = prop_above(hours)
    med = median(hours)

    print(f"Average hours exercised: {avg:.2f}")
    print(f"Proportion above average: {prop:.2f}")
    print(f"Median hours exercised: {med:.2f}")

if __name__ == "__main__":
    main()

