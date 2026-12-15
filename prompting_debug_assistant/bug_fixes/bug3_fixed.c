#include <stdio.h>

/**
 * main - prints 1 to 10 and says if each is even or odd
 *
 * Return: Always 0
 */
int main(void)
{
	int i;

	for (i = 1; i <= 10; i++)
	{
		if (i % 2 == 0)
			printf("%d is even\n", i);
		else
			printf("%d is odd\n", i);
	}
	return (0);
}
