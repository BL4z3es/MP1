import matplotlib.pyplot as plt

months = ['January', 'February', 'March', 'April', 'May', 'June',
              'July', 'August', 'September', 'October', 'November', 'December']
def plot_months(data):
    
    plt.plot(months, data, marker='o')
    plt.title('Monthly Data')
    plt.xlabel('Months')
    plt.ylabel('Temperature (°C)')
    plt.show()



def plot_1month(data, month):
    days = list(range(1, len(data) + 1))
    
    plt.plot(days, data, marker='o')
    plt.title(f'Daily Data for {month}')
    plt.xlabel('Days')
    plt.ylabel('Temperature (°C)')
    plt.show()


def plotyears(data, years):
    plt.plot(years, data, marker='o')
    plt.title('Yearly Data')
    plt.xlabel('Years')
    plt.ylabel('Temperature (°C)')
    plt.show()



def plotallmothavg(data, months = ['January', 'February', 'March', 'April', 'May', 'June',
              'July', 'August', 'September', 'October', 'November', 'December']):
    plt.plot(months, data, marker='o')
    plt.title('Average Monthly Data Over Years')
    plt.xlabel('Months')
    plt.ylabel('Average Temperature (°C)')
    plt.show()


def plotallyears(data):
    m12months = months *12
    print(m12months) 
    for i in range(len(data)//12):
        plt.plot(months, data[i*12:(i+1)*12], marker='o', label=f'Year {i+1}')
    plt.title('Average Yearly Data Over Months')
    plt.xlabel('Months')
    plt.ylabel('Average Temperature (°C)')

    plt.show()



def plotallyearscontinous(data):
    #Make the data continous with the x axis repeating
    m12months = months *12
    print(m12months) 
    plt.plot(m12months, data, marker='o')
    plt.title('Average Yearly Data Over Months')
    plt.xlabel('Months')
    plt.ylabel('Average Temperature (°C)')
    plt.show()



if __name__ == "__main__":
    # Example usage
    monthly_data = [30, 32, 45, 50, 60, 70, 75, 73, 65, 55, 40, 35]
    plot_months(monthly_data)
    
    january_data = [30, 31, 29, 28, 32, 33, 30, 31, 29, 28, 30, 31, 32, 33, 30,
                    29, 28, 30, 31, 32, 33, 30, 29, 28, 30, 31, 32, 33, 30,
                    29, 28, 30]
    plot_1month(january_data, 'January')




