Feature: Task One - Dynamically Loaded Page Elements

  Scenario: Text appears after clicking Start
    Given I open "http://the-internet.herokuapp.com/dynamic_loading/2"
    When I click Start
    Then I see "Hello World!"

