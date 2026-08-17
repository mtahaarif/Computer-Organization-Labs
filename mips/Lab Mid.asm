.data
Array:.asciiz "Enter the Numbers:"
.text
li $v0,4
la $a0,Array
syscall
li $v0,5
syscall
addi $s0,$v0,0
li $v0,1
move $a0,$s0
syscall

