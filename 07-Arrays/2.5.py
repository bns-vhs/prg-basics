# 5x5 cinema seating
# A = Available, B = Booked
cinema_seats = [
   ['A', 'A', 'B', 'A', 'A'],
   ['A', 'B', 'B', 'A', 'A'],
   ['A', 'A', 'A', 'A', 'B'],
   ['B', 'A', 'A', 'A', 'A'],
   ['A', 'B', 'A', 'A', 'A']
]

def seats_total(seats):
    total = 0
    for row in seats:
      total += len(row)
    return total

def seats_available(seats):
   available=0
   for row in seats:
      for seat in row:
       if seat == 'A':
         available+=1
   return available

def seats_booked(seats):
   booked = 0
   for row in seats:
      for seat in row:
         if seat == "B":
            booked=+1
   return booked

def seat_status(seats, row, place):
   for row in seats:
      for place in row:
         if place == "A":
            status== available 
         else
   return ...

print('CINEMA INFORMATION TABLE')
print('Total seats:',seats_total(cinema_seats))
print('Seats available:',seats_available(cinema_seats))
print('Seats booked:', seats_booked(cinema_seats))
print('Seat in row 1, place 1:', ...)
print('Seat in row 5, place 5:', ...)
print('Seat in row 3, place 5:', ...)