import practise as input

def test_practise_average():
    testnumbers = [1,2,3,4,5,6,7,8]
    testeverage = sum(testnumbers)/len(testnumbers)
    assert testeverage == input.calc_average_temperature(testnumbers)

def test_practise_mini():
    testnumbers = [1,3,5,7,9]
    result =[1,9]
    assert result == input.calc_min_max_temperature(testnumbers)

def test_parctise_median():
    testnumbers = [1,2,3,4,5,6,7,8]
    result = 4.5
    assert result == input.calc_median_temperature(testnumbers)


