PASS

## Blocking

None.

## Non-blocking

- "Public sites usually show no port. An address starting `https` (web traffic that is scrambled so others cannot read it) uses port 443 unless another number is written." I had to read it twice to get that the port is still there, just not shown.
- Picture, arrow 2 "who knows it?": it goes straight to my domain's DNS server, while step 2 says the resolver asks other DNS servers on the way. I can follow it, but the picture looks shorter than the text.

## In my own words

Computers are reached by a number (IP address); people type a name (domain). DNS holds the list of which name goes with which number, and I rent the name from a registrar. `localhost` only means the device you are holding, so customers cannot use it to reach my laptop.

Limit it ends on: the client can find the server but still has to say what it wants in a form the server understands.
