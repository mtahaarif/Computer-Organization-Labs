#Muhammad Taha , Muhammad Junaid , CE-44 syn B
#This code splits the sentence into words and prints them separately
.data 
entered:.asciiz "Entered string: "
input:.asciiz "Assignment Question 7"
newline:.asciiz "\n"
result:.asciiz "Result: "
word1:.space 10
word2:.space 8
.text 
li $v0,4
la $a0, entered
syscall

li $v0,4
la $a0,input
syscall
li $v0,4
la $a0,newline
syscall
li $v0,4
la $a0,result
syscall

jal Splitting1
addi $t0,$zero,11
li $v0,4
la $a0,newline
syscall

jal Splitting2
addi $t0,$zero,20
li $v0,4
la $a0,newline
syscall
li $v0,11
lb $a0,input($t0)
syscall

jal Exit

Splitting1:
beq $t0,10,Exit1
lb $a0,input($t0)
li $v0,11
syscall 
addi $t0,$t0,1
b Splitting1
Exit1:
jr $ra

Splitting2:
beq $t0,19,Exit2
lb $a0,input($t0)
li $v0,11
syscall 
addi $t0,$t0,1
b Splitting2
Exit2:
jr $ra

Exit:
