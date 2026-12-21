#include <stdio.h>
#include <string.h>

/**
 * reverse_string - reverses a string in place
 * @s: the string to reverse
 */
void reverse_string(char *s)
{
	int i, len;
	char tmp;

	len = strlen(s)
	for (i = 0; i < len / 2; i++
	{
		tmp = s[i];
		s[i] = s[len - 1 - i];
		s[len - 1 - i] = tmp;
	}
}

int main(void)
{
	char word[] = "Holberton";

	reverse_string(word);
	printf("%s\n", word); /* expected: notrebloH */
	return (0);
}
