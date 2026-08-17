.data 
Array:.word 1,2,3,4,5,6,7,8,9,10
comma:.asciiz ","
.text 
print:
beq $t0,40,Done
li $v0,1
lw $a0,Array($t0)
syscall 
li $v0,4
la $a0,comma
syscall
addi $t0,$t0,4
b print
Done: