#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <pthread.h>

#define BLINKS 25

typedef struct {
    char *stone;
} StoneData;

void *blinker(void *arg) {
    StoneData *data = (StoneData *)arg;
    char *stone = data->stone;

    for (int b = 0; b < BLINKS; ++b) {
        int value = atoi(stone);
        if (value == 0) {
            free(stone);
            stone = strdup("1");
        } else if (strlen(stone) % 2 == 0) {
            int mid = strlen(stone) / 2;
            char left[mid + 1];
            char right[mid + 1];
            strncpy(left, stone, mid);
            left[mid] = '\0';
            strcpy(right, stone + mid);

            free(stone); // Free previous allocation
            asprintf(&stone, "%s%s", left, right);
        } else {
            free(stone);
            asprintf(&stone, "%d", value * 2024);
        }
    }

    data->stone = stone; // Update the stone data in the original structure
    return NULL;
}

int main() {
    FILE *file = fopen("aoc11.text", "r");
    if (!file) {
        perror("Failed to open file");
        return EXIT_FAILURE;
    }

    StoneData *stones = NULL;
    int num_stones = 0;
    char line[1024];

    while (fgets(line, sizeof(line), file)) {
        char *token = strtok(line, " \n");
        while (token) {
            stones = realloc(stones, (num_stones + 1) * sizeof(StoneData));
            if (!stones) {
                perror("Failed to realloc stones array");
                return EXIT_FAILURE;
            }
            stones[num_stones].stone = strdup(token);
            if (!stones[num_stones].stone) {
                perror("Failed to strdup token");
                return EXIT_FAILURE;
            }
            num_stones++;
            token = strtok(NULL, " \n");
        }
    }

    fclose(file);

    pthread_t threads[num_stones];

    for (int i = 0; i < num_stones; ++i) {
        pthread_create(&threads[i], NULL, blinker, (void *)&stones[i]);
    }

    for (int i = 0; i < num_stones; ++i) {
        pthread_join(threads[i], NULL);
    }

    char *combined_result = NULL;
    size_t combined_length = 0;

    for (int i = 0; i < num_stones; ++i) {
        size_t stone_len = strlen(stones[i].stone);
        combined_result = realloc(combined_result, combined_length + stone_len + 2);
        if (!combined_result) {
            perror("Failed to realloc combined result");
            return EXIT_FAILURE;
        }
        strcpy(combined_result + combined_length, stones[i].stone);
        combined_length += stone_len;
        combined_result[combined_length] = ' ';
        combined_length++;
        free(stones[i].stone);
    }

    if (combined_result) {
        combined_result[combined_length - 1] = '\0'; // Null terminate the combined result
        printf("Combined Stones: %s\n", combined_result);
        free(combined_result);
    }

    free(stones);

    return EXIT_SUCCESS;
}
