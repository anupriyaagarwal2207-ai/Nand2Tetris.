// Box.asm - K = 05
// Start row 5, height 20, width 32 pixels

(CHECK)
@KBD
D=M
@SETBLACK
D;JGT

@R15
M=0
@PAINT
0;JMP

(SETBLACK)
@R15
M=-1

(PAINT)
@16544
D=A
@R13
M=D

@20
D=A
@R14
M=D

(ROW)
@R15
D=M
@R13
A=M
M=D

@R13
M=M+1

@R15
D=M
@R13
A=M
M=D

@R13
D=M
@31
D=D+A
@R13
M=D

@R14
M=M-1
D=M
@ROW
D;JGT

@CHECK
0;JMP