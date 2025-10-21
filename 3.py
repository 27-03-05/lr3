from logging import*
from random import*
basicConfig(level=DEBUG, filename='py_log.log', filemode="w", format = "%(asctime)s %(levelname)s %(meesage)s")

q=[]
e=[]   
r=[]
t=[]
y=[]
p=[]
for i in range(1000):
    q.append(randint(1,200))
    e.append(randint(1,200))
    r.append(randint(1,200))
    t.append(randint(1,200))
    y.append(randint(1,200))
    p.append(randint(1,200))

#пузырьковая сортировка
def bubble_sort(a):  
    info('start programm')
    flag = True
    swap = 0   
    while flag:   
        flag=False
        for i in range(len(a) - 1):
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                flag = True    
    info('finish programm') 
bubble_sort(r)    
print(r)


#сортировка выборкой
def selection_sort(a):  
     info('start programm')
     for i in range(len(a)):
       lowest_value_index = i
       for j in range(i + 1, len(a)):
            if a[j] < a[lowest_value_index]:
                lowest_value_index = j
       
       a[i], a[lowest_value_index] = a[lowest_value_index], a[i]
     info('finish programme')
selection_sort(y)
print(y)

random_list_of_nums = [12, 8, 3, 20, 11]  
selection_sort(random_list_of_nums)  
print(random_list_of_nums)      

#cортировка вставками
def insertion_sort(a):  
    info('start programm')
    for i in range(1, len(a)):
        item_to_insert = a[i]
        j = i - 1
        while j >= 0 and a[j] > item_to_insert:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = item_to_insert
    info('finish programm')
insertion_sort(p)
print(p)

#пирамидная сортировка
def heapify(nums, heap_size, root_index):  
    largest = root_index
    left_child = (2 * root_index) + 1
    right_child = (2 * root_index) + 2
    if left_child < heap_size and nums[left_child] > nums[largest]:
        largest = left_child

    if right_child < heap_size and nums[right_child] > nums[largest]:
        largest = right_child

   
    if largest != root_index:
        nums[root_index], nums[largest] = nums[largest], nums[root_index]
        heapify(nums, heap_size, largest)

def heap_sort(nums):  
    info('start programm')
    n = len(nums)
    for i in range(n, -1, -1):
        heapify(nums, n, i)
    for i in range(n - 1, 0, -1):
        nums[i], nums[0] = nums[0], nums[i]
        heapify(nums, i, 0)
    info('finish programm')
heap_sort(e)
print(e)


#сортировка слиянием
def merge(left_list, right_list):  
    sorted_list = []
    left_list_index = right_list_index = 0
    left_list_length, right_list_length = len(left_list), len(right_list)

    for _ in range(left_list_length + right_list_length):
        if left_list_index < left_list_length and right_list_index < right_list_length:
            if left_list[left_list_index] <= right_list[right_list_index]:
                sorted_list.append(left_list[left_list_index])
                left_list_index += 1
            else:
                sorted_list.append(right_list[right_list_index])
                right_list_index += 1

        elif left_list_index == left_list_length:
            sorted_list.append(right_list[right_list_index])
            right_list_index += 1
        elif right_list_index == right_list_length:
            sorted_list.append(left_list[left_list_index])
            left_list_index += 1
    return sorted_list

def merge_sort(nums):  
    if len(nums) <= 1:
        return nums
    mid = len(nums) // 2
    left_list = merge_sort(nums[:mid])
    right_list = merge_sort(nums[mid:])
    return merge(left_list, right_list)

def partition(nums, low, high):  
   
    pivot = nums[(low + high) // 2]
    i = low - 1
    j = high + 1
    while True:
        i += 1
        while nums[i] < pivot:
            i += 1
        j -= 1
        while nums[j] > pivot:
            j -= 1
        if i >= j:
            return j
        nums[i], nums[j] = nums[j], nums[i]

def quick_sort(nums):  
   info('start programm')
   def _quick_sort(items, low, high):
        if low < high:
            split_index = partition(items, low, high)
            _quick_sort(items, low, split_index)
            _quick_sort(items, split_index + 1, high)
   _quick_sort(nums, 0, len(nums) - 1)
   info('finish programm')
quick_sort(t)
print(t)