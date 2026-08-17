.data 
Num:.asciiz "Enter a Number: "
.text 
li $v0,4
la $a0,Num
syscall
li $v0,5
syscall

addi $s0,$v0,0
li $s2,0
Loop:
ble $s0,10,Exit
rem $s3,$s0,10
move $a0,$s3
li $v0,1
syscall
add $s2,$s2,$s3
div $s0,$s0,10
b Loop
Exit:
move $a0,$s2
li $v0,1
syscall

