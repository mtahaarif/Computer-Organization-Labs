.data 
input:.asciiz "Enter the number: "
.text 
li $v0,4
la $a0,input
syscall
li $v0,5
syscall
move $t0,$v0
andi $s0,$t0,1
beqz $s0,Even
andi $t0,4294967294
li $v0,1
move $a0,$t0
syscall
b Exit
Even:
ori $t0,1
li $v0,1
move $a0,$t0
syscall
Exit: