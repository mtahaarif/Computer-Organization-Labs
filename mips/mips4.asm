.data
message:.asciiz "Enter the number"
.text
li $gp,0x10010000
li $v0,4
la $a0,0($gp)
syscall 