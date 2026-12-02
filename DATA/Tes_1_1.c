#include <stdio.h>

int main()
{
    int array[] = {10, 22, 13, 41};
    int total = 0;

    for (int i = 0; i < sizeof(array) / sizeof(int); i++)
    {
        total += array[i];
    }

    printf("%d", total);
    return 0;
}
