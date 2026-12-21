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

	len = strlen(s);
	for (i = 0; i < len / 2; i++)
	{
		tmp = s[i];
		s[i] = s[len - 1 - i];
		s[len - 1 - i] = tmp;
	}
}

int main(void)
{
	char word[] = "Holberton";
	char even[] = "abcd";
	char one[] = "a";
	char empty[] = "";

	reverse_string(word);
	reverse_string(even);
	reverse_string(one);
	reverse_string(empty);
	printf("%s\n", word);
	printf("%s\n", even);
	printf("%s\n", one);
	printf("[%s]\n", empty);
	return (0);
}
