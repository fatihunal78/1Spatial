Feature: Task Two - Large & Deep DOM

  Scenario: Count nested divs under Siblings
    Given I open "https://the-internet.herokuapp.com/large"
    When I count nested divs under Siblings with class containing parent
    Then there are 50 nested divs

