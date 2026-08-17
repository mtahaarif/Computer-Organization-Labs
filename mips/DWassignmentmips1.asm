#Muhammad Taha , Muhammad Junaid , CE-44 SYN B
#This code contains solution of 2nd question of DW assignment from problem 1-4 of the table.
#This code is designed for the array of length five.
.data 
arr:.space 20
input:.asciiz "Enter the Numbers in Array one by one: "
comma:.asciiz ","
your_array:.asciiz "Your array is: "
Max_value:.asciiz "Max value from array is: "
Average_value:.asciiz "Average value from array is: "
newline:.asciiz "\n"
.text 
li $v0,4
la $a0,input
syscall
addi $t0,$zero,0
jal Taking_inputs
addi $t0,$zero,0
li $v0,4
la $a0,your_array
syscall
jal printing_array
li $v0,4
la $a0,newline
syscall 
addi $t0,$zero,0
li $v0,4
la $a0,Average_value
syscall
jal finding_average
li $v0,4
la $a0,newline
syscall 
addi $t0,$zero,0
li $v0,4
la $a0,Max_value
syscall
jal finding_max
li $v0,1
move $a0,$t4
syscall 

jal Exit

#press Enter after writing every number which is to be written in array otherwise code will not run.
Taking_inputs:
li $v0,5
syscall 
move $a0,$v0
sw $a0,arr($t0)
addi $t0,$t0,4
bne  $t0,20,Taking_inputs
jr $ra

printing_array: #This procedure prints the integers of array.
li $v0,1
lw $a0,arr($t0)
syscall 
li $v0,4
la $a0,comma
syscall 
addi $t0,$t0,4
bne $t0,20,printing_array
jr $ra

finding_average: #This procedure finds the average value of the array.
lw $t3,arr($t0)
add $t1,$t1,$t3
addi $t0,$t0,4
bne  $t0,20,finding_average
div $t1,$t1,5
li $v0,1
move $a0,$t1
syscall 
jr $ra

finding_max: #This procedure finds the maximum value from character of arrays
lw $t3,arr($t0)
addi $t0,$t0,4
lw $t2,arr($t0)
ble $t3,$t2,Greater
move $t4,$t3
bne $t0,16,finding_max
jr $ra
Greater:
move $t4,$t2
bne $t0,16,finding_max
jr $ra

Exit:
