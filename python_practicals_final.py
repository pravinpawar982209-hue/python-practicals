# Experiment No. 1
def experiment_1():
    try:
        a = float(input('Enter first number: '))
        b = float(input('Enter second number: '))
        print('Addition:', a + b)
        print('Subtraction:', a-b)
        print('Multiplication:', a * b)
        print('Division:', a / b if b != 0 else 'Undefined')
        if input('Advanced calculations? (yes / no): ') == 'yes':
            print('Power:', a ** b)
            print('Modulus:', a % b if b != 0 else 'Undefined')
    except (ValueError, ArithmeticError):
        print('Invalid input or calculation')


# Experiment No. 2
def experiment_2():
    mass = float(input('Enter mass in kg: '))
    print('Earth weight:', mass * 9.81, 'N')
    print('Moon weight:', mass * 1.62, 'N')


# Experiment No. 3
def experiment_3():
    assignments = ['Python', 'DBMS', 'Maths']
    assignments.append(input('New assignment: '))
    completed = input('Completed assignment: ')
    if completed in assignments:
        assignments.remove(completed)
    print('Updated list:', assignments)


# Experiment No. 4
def experiment_4():
    message = input('Enter coded message: ')
    secret = input('Enter secret message: ')
    if secret in message:
        print('Message found')
    else:
        print('Message not found')


# Experiment No. 5
def experiment_5():
    n = int(input('Number of students: '))
    if n <= 0:
        print('Enter at least one student')
        return

    total = 0
    for i in range(n):
        marks = 0
        for j in range(5):
            marks += float(input('Enter marks: '))
        avg = marks / 5
        print('Student average:', avg)
        total += avg
    print('Class average:', total / n)


# Experiment No. 6
def experiment_6():
    while True:
        p = input('Enter password: ')
        if p == 'stop':
            break
        if len(p) >= 8 and p.lower() != p and p.upper() != p:
            print('Strong password')
        else:
            print('Weak password')


# Experiment No. 7
def calculate_calories(carbs, fat, protein):
    return carbs * 4 + fat * 9 + protein * 4


def experiment_7():
    carbs = float(input('Carbs: '))
    fat = float(input('Fat: '))
    protein = float(input('Protein: '))
    print('Calories:', calculate_calories(carbs, fat, protein))


# Experiment No. 8
def calculate_area(a, b=0, shape='circle'):
    if shape == 'circle':
        return 3.14 * a * a
    elif shape == 'rectangle':
        return a * b
    elif shape == 'triangle':
        return 0.5 * a * b


def experiment_8():
    print('Circle:', calculate_area(5))
    print('Rectangle:', calculate_area(4, 5, 'rectangle'))
    print('Triangle:', calculate_area(4, 5, 'triangle'))


# Experiment No. 9
def experiment_9():
    with open('data.txt', 'r') as f:
        print(f.read())


# Experiment No. 10
def experiment_10():
    import matplotlib.pyplot as plt
    x = [1, 2, 3, 4]
    y = [10, 20, 15, 30]
    plt.plot(x, y)
    plt.show()
    plt.scatter(x, y)
    plt.show()
    plt.boxplot(y)
    plt.show()
    plt.bar(x, y)
    plt.show()
    plt.hist(y)
    plt.show()


if __name__ == '__main__':
    experiments = [experiment_1, experiment_2, experiment_3, experiment_4,
                   experiment_5, experiment_6, experiment_7, experiment_8,
                   experiment_9, experiment_10]
    choice = input('Enter experiment number (1-10): ')
    if choice.isdigit() and 1 <= int(choice) <= 10:
        experiments[int(choice) - 1]()
    else:
        print('Invalid experiment number')
