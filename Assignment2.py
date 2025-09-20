# Program Name: Assignment2.py
# Course: IT3883
# Student Name: Quin Costales
# Assignment Number: Lab #2
# Due Date: 9/19/2025
def main():
    # Ask for filename
    inputfilename = input("Input file name: ")
    studnts = []  # list to store (name, average) tuples
    try:
        # Open fiel
        with open(inputfilename, "r") as file:
            for line in file:
                parts = line.strip().split()
                if len(parts) == 7:  # name + 6 scores
                    name = parts[0]
                    scores = list(map(float, parts[1:]))  # convert strings to numbers
                    avg = sum(scores) / len(scores)  #average
                    studnts.append((name, avg))



        # Sorting average in descending order
        studnts.sort(key=lambda x: x[1], reverse=True)
        # results
        for name, avg in studnts:
            print(f"{name} {avg:.2f}")
    except FileNotFoundError:
        print("Error: file not found.")
# Run
if __name__ == "__main__":
    main()
