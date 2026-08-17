.data 
Array:.asciiz "Enter the number of Elements of Arrays: "
.text 
li $v0,4
la $a0,Array
syscall 
li $v0,5
syscall 

addi $s0,$v0,0
addi $s1,$s1,0
Loop:
beq $s1,$s0,Exit1
rem $s2,$s1,2
bnez $s2,else
addi $t3,$s1,10
addi $s1,$s1,1
b Loop
else:
addi $t3,$s1,-10
addi $s1,$s1,1
b Loop
Exit1:
addi $s1,$zero,1
Anotherloop:
beq $s1,$s0,Exit
move $a0,$t3
li $v0,1
syscall 
addi $s1,$s1,1
b Anotherloop
Exit:
