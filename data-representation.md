## Our First Eight Colors
By combining different amounts of red, green, and blue lights, you can get any color you like. In computer colors, think of it like three knobs, and each knob controls one of the three colors.

Example

Let’s say that each of the three colors can be either on or off, i.e., each has two states.

The red light can be either on or off
The green light can be either on or off
The blue light can be either on or off
These states give us 2 × 2 × 2 = 8, that’s eight different colors.

![](assets/8-colors.png)

If a computer were limited to 8 colors, it would only need to indicate which color is “switched on” and which is “switched off.” In fact, it can use three digits of 1 and 0 to represent the states of red, green, and blue. For example, 111 would be all 3 lights switched on, while 100 would be only the red switched on. This digit, which can be either 1 or 0, is called a bit.

Now, a computer can represent any of the 8 colors. If this is still unclear, a detailed list is shown in the table below.

| Color Representation | Representation Meaning | Color Name
000	All colors are off	Black
001	Only blue is on	Blue
010	Only green is on	Green
100	Only red is on	Red
011	Green and blue are on	Cyan
101	Red and blue are on	Magenta
110	Red and green are on	Yellow
111	All colors are on	White

We just provided a way to represent a color in a palette of 8 colors.

## From 8 to 16,000,000

Being limited to eight colors is inconvenient, as we prefer millions of colors. It would be convenient if each of the 3 lights (red, green, and blue) had 256 levels instead of just 2 (on or off). Let’s repeat the same math as earlier: 256 × 256 × 256 = 16,777,216. That’s more than 16 million colors; that covers most of our needs.

One bit is enough to represent 2 states: on and off. We need 8 bits to express 256 states. In most textbooks, **a group of 8 bits** is referred to as a **byte**; however, you can also use the term **octet**.

Putting all this together, you would realise that a color is now represented as 3 × 8 bits, or 3 bytes (24 bits). For example, one green color used on this page is represented as 10100011 11101010 00101010; that’s not a very convenient way to type or read color codes. Here comes the hexadecimal representation to the rescue!

## Hexadecimal Representation

Hexadecimal representation makes it easy to combine 4 bits into a single character, a hexadecimal digit, to be specific. For now, please think of the hexadecimal digits as symbols where each symbol represents a set of 4 bits. We will revisit hexadecimal numbers in Task 3.

Hexadecimal Digit	Binary Representation
0	0000
1	0001
2	0010
3	0011
4	0100
5	0101
6	0110
7	0111
8	1000
9	1001
A	1010
B	1011
C	1100
D	1101
E	1110
F	1111
Going back to the green color, instead of typing 10100011 11101010 00101010, we can type A3EA2A. In fact, that’s how you specify the color in graphics programs. For your convenience, the attached static site helps you convert a hex color into its binary and decimal representations, along with a color preview.

To summarise what we have covered so far:

In real-life applications, a color is represented in 24 bits, i.e., 3 bytes
Each byte can represent 256 different values
Each of the three bytes specifies the intensity of the red, green, and blue lights
Every 4 bits are represented by one hexadecimal digit
Each byte is represented as two hexadecimal digits
Click on the View Site button below and use it to answer the following questions.