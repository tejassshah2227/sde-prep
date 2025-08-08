# You need to connect to a tcp server running on port 8001. The objective is to connect to it and read responses from it.
# The tcpserver will return a series of numbers in the random order in the following format:
# b::size_of_data:list_of_nums_separated_by_comma

# Write a tcp client that can read from this server, sort the numbers and print to stdout.

# The server example can be mocked out like so 
# (its a simple socat that randomizes numbers and sends the response in the format above)


# socat TCP-LISTEN:8001,fork,reuseaddr EXEC:'bash -c "NUMS=(shuf−i1−100−n20∣paste−sd,);SIZE=(shuf -i 1-100 -n 20 | paste -sd,); SIZE=(shuf−i1−100−n20∣paste−sd,);SIZE={#NUMS}; echo "b:SIZE:SIZE:SIZE:NUMS""'

# Example outputs for the server: 

# b:59:42,18,91,3,75,26,54,88,11,63,29,47,84,5,37,72,19,56,93,8 
# b:57:7,23,65,39,81,12,50,94,31,77,4,58,86,17,42,69,27,53,95,10


#client-side 
import socket

# clientsocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# clientsocket.connect(('localhost', 8089))
# clientsocket.send('hello')


def Main():
    server = ('0.0.0.0', 8001) # replace with server IP_addr
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect(server)
    print(f"here:{s},{server}")
    while True:
        # message = input("[enter q to quit] -> ")
        # if message == 'q': break
        # s.sendto(message.encode('utf-8'), server)
        data, _ = s.recvfrom(1024)
        print(f"data={data}")
        data = data.decode('utf-8')
        print("Received from server: " + (data))
        print(data.split(':'))
        break
    s.close()
    
Main()