from rules import is_valid_age
from rules import is_password_valid

def test_is_valid_age():
    #Arrange
    age1 = 13
    age2 = 14
    age3 = 18
    age4 = 19
    #Act
    result1 = is_valid_age(age1)
    result2 = is_valid_age(age2)
    result3 = is_valid_age(age3)
    result4 = is_valid_age(age4)
    #Assert
    assert result1 == False
    assert result2 == True
    assert result3 == True
    assert result4 == False

def test_is_password_valid():
    # Arrange
    password1 = "1234567"
    password2 = "12345678"
    # Act
    result1 = is_password_valid(password1)
    result2 = is_password_valid(password2)
    # Assert
    assert result1 == False
    assert result2 == True