Feature: Order transactions
  Tests related to order transactions

  Scenario Outline: Verify order success message shown in details page
    Given place the item order with <username>
    And the user is on landing page

    When I login to portal with <username>
    And navigate to the orders page
    And select the orderId

    Then order message is successfully displayed

    Examples:
      | username                |
      | golestan1369@gmail.com  |

