#Muhammad Taha , Muhammad Junaid , CE-44 syn B
#This code contains check for whether the entered string is palindrome or not
#This code is designed for 5 character word for custom character word change .space to desired value.
.data 
userinput:.space 6
input:.asciiz "Enter the string: "
palindrome:.asciiz "The string is Palindrome."
not_palindrome:.asciiz "The string is not Palindrome"
newline:.asciiz "\n"
.text 
li $v0,4
la $a0,input
syscall 
li $v0,8
la $a0,userinput
li $a1,6         #change 6 if you desire custom length of string
syscall 
addi $t0,$zero,0
addi $t1,$zero,4
palindrome1:
lb $t2,userinput($t0)
lb $t3,userinput($t1)
bne $t2,$t3,Notpalindrome
beq $t0,$t1,Exit
addi $t0,$t0,1
add $t1,$t1,-1
b palindrome1
Notpalindrome:
li $v0,4
la $a0,newline
syscall
li $v0,4
la $a0,not_palindrome
syscall
jal Exit1
Exit:
li $v0,4
la $a0,newline
syscall
li $v0,4
la $a0,palindrome
syscall
Exit1:
