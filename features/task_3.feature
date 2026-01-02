Feature: Task Three - Challenging DOM

  Scenario: Diceret third row value
    Given I open "http://the-internet.herokuapp.com/challenging_dom"
    When I get Diceret column row 3
    Then value is "Phaedrum2"

  Scenario: Total table cells count
    Given I open "http://the-internet.herokuapp.com/challenging_dom"
    When I count table cells
    Then there are 70 cells

  Scenario Outline: Amet column values
    Given I open "http://the-internet.herokuapp.com/challenging_dom"
    When I get Amet column values
    Then value <value> should be in Amet column

    Examples:
      | value          |
      | Consequuntur0  |
      | Consequuntur1  |
      | Consequuntur2  |
      | Consequuntur3  |
      | Consequuntur4  |
      | Consequuntur5  |
      | Consequuntur6  |
      | Consequuntur7  |
      | Consequuntur8  |
      | Consequuntur9  |

  Scenario: Table coordinates
    Given I open "http://the-internet.herokuapp.com/challenging_dom"
    When I find coordinates of "Definiebas7" and "Iuvaret7"
    Then "Definiebas7" is at Column 4 and Row 8
    And "Iuvaret7" is at Column 1 and Row 8

  Scenario: Button values change
    Given I open "http://the-internet.herokuapp.com/challenging_dom"
    When I capture button values
    And I click green button
    Then button values changed

