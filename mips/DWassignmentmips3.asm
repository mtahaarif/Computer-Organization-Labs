#Muhammad Taha , Muhammad Junaid CE-44 syn B
#This code compares two strings and returns 0 if they are unequal and 1 if they are equal
#This code checks two "Hello World" strings if you want to check other strings change the values of str1 and str2 to your custom strings
.data 
str1:.asciiz "Hello world"
str2:.asciiz "Hello world"
answer:.asciiz "The answer must be "
.text 
addi $t0,$zero,0

Comparing:
lb $t2,str1($t0)
lb $t3,str2($t0)
bne $t2,$t3,Not_equal
beq $t0,10,Quit
addi $t0,$t0,1
b Comparing

Not_equal:
li $v0,4
la $a0,answer
syscall
li $v0,1
li $a0,0
syscall 
jal Exit

Quit:
li $v0,4
la $a0,answer
syscall
li $v0,1
li $a0,1
syscall 

Exit:
