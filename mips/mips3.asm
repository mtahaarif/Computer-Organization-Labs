.data
message:.asciiz "Enter the number"
positive:.asciiz "your number is positive"
negative:.asciiz "your number is negative"
.text
li $v0,4
la $a0,message
syscall 

li $v0,5
syscall
addi $s0,$v0,0
slt $s1,$s0,$zero
addi $t0,$t0,1

beq $s1,$t0,Exit
li $v0,4
la $a0,positive
syscall 
b Exit
Else:
li $v0,4
la $a0,negative
syscall

Exit: