from rules import is_valid_age
from rules import is_password_valid

def test_is_valid_age():
    #Arrange
    age=15
    #Act
    result=is_valid_age(age)
    #Assert
    assert result == True

def test_is_password_valid():
    # Arrange
    password="12345678"
    # Act
    result=is_password_valid(password)
    # Assert
    assert result == True