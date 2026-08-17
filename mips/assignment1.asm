.data 
input:.asciiz "Enter the Number"
B:.word 
result:.word 
.text 
li $gp,0x10010000
li $v0,4
la $a0,input
syscall 
li $v0,5
syscall 
addi $s0,$v0,0
addi $t0,$t0,10
addi $t2,$t2,0

bgt $s0,$t0,Exit
rem $t1,$s0,10
sw $t1,4($gp)

li $v0,1
la $a0,4($gp)
syscall 

add $t2,$t2,$t1
div $s0,$s0,10

b Exit
Exit:
sw $t2,8($gp)
li $v0,1
la $a0,8($gp)
syscall 

