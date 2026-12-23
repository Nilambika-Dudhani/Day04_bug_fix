
Ticket 1: The empty list was created inside the loop. I moved it above the loop to store all product names.

Ticket 2: The total was overwritten in every iteration. I changed it to accumulate the product prices.

Ticket 3: The range stopped before max_qty. I added 1 to include the final quantity.

Ticket 4: The countdown was not working because range was counting upwards. I added a negative step.

Ticket 5: The masking condition hid only four digits. I used len(phone) - 4 to hide all digits except the last four.

Ticket 6: The while loop allowed purchases beyond the budget. I changed the condition to check whether the next purchase fits.

Ticket 7: The break statement stopped the entire loop when stock was zero. I replaced it with continue.

Ticket 8: The break statement was outside the if condition. I moved it inside so the search stops only when a match is found.

Ticket 9: The set.add() method returns None. I removed the assignment and directly added the product name to the set.

Ticket 10: The category counting conditions were reversed. I initialized new categories with 1 and incremented existing categories.
