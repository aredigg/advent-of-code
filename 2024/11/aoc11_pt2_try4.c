#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define INITIAL_RESULT_CAPACITY 1000
#define STONE_STR_BUFFER_SIZE 20

// Function to split number into two parts if even number of digits. Returns updated index in array.
int split_and_store(long* results, int index, long number, int* capacity) {
    char numStr[STONE_STR_BUFFER_SIZE];
    sprintf(numStr, "%ld", number);
    int length = strlen(numStr);

    if (length % 2 == 0) {
        int halfLength = length / 2;
        char firstHalfStr[STONE_STR_BUFFER_SIZE / 2], secondHalfStr[STONE_STR_BUFFER_SIZE / 2];
        strncpy(firstHalfStr, numStr, halfLength);
        firstHalfStr[halfLength] = '\0';
        strcpy(secondHalfStr, numStr + halfLength);

        long firstHalf = atol(firstHalfStr);
        long secondHalf = atol(secondHalfStr);

        results[index++] = firstHalf;

        // Resize results array if necessary
        if (index >= *capacity - 1) {
            *capacity *= 2;
            results = realloc(results, *capacity * sizeof(long));
            if (!results) {
                fprintf(stderr, "Memory reallocation failed.\n");
                exit(EXIT_FAILURE);
            }
        }

        results[index++] = secondHalf;
    } else {
        results[index++] = number * 2024L;
    }
    return index;
}

// Function to process each stone with a specified number of blinks
int process_stone(long stone, int blinks, long** allResults, int* allResultsIndex, int* allResultsCapacity) {
    int capacity = INITIAL_RESULT_CAPACITY;
    long* results = malloc(capacity * sizeof(long));
    int index = 0;

    if (!results) {
        fprintf(stderr, "Memory allocation failed.\n");
        exit(EXIT_FAILURE);
    }

    results[index++] = stone;

    for (int i = 0; i < blinks; i++) {
        int newSize = 0;
        for (int j = 0; j < index; j++) {
            long current = results[j];
            if (current == 0) {
                current = 1;
                (*allResults)[(*allResultsIndex)++] = current;
            } else {
                newSize = split_and_store(results, newSize, current, &capacity);
            }
        }
        index = newSize;

        // Display progress for each blink
        printf("Processed Blink %d for stone %ld. Current results size: %d\n", i + 1, stone, index);
    }

    // Expand allResults if needed
    for (int i = 0; i < index; i++) {
        if (*allResultsIndex >= *allResultsCapacity) {
            *allResultsCapacity *= 2;
            *allResults = realloc(*allResults, *allResultsCapacity * sizeof(long));
            if (!*allResults) {
                fprintf(stderr, "Memory reallocation failed.\n");
                exit(EXIT_FAILURE);
            }
        }
        (*allResults)[(*allResultsIndex)++] = results[i];
    }

    free(results);
    return index;
}

int main() {
    FILE* inputFile = fopen("aoc11.text", "r");
    FILE* outputFile = fopen("aoc11-o.text", "w");

    if (!inputFile || !outputFile) {
        fprintf(stderr, "Unable to open file.\n");
        return EXIT_FAILURE;
    }

    int allResultsCapacity = INITIAL_RESULT_CAPACITY;
    long* allResults = malloc(allResultsCapacity * sizeof(long));
    int allResultsIndex = 0;
    long stone;
    int blinks = 75;  // Set the number of blinks

    while (fscanf(inputFile, "%ld", &stone) == 1) {
        process_stone(stone, blinks, &allResults, &allResultsIndex, &allResultsCapacity);
    }

    for (int i = 0; i < allResultsIndex; i++) {
        fprintf(outputFile, "%ld ", allResults[i]);
    }

    fclose(inputFile);
    fclose(outputFile);
    free(allResults);

    printf("Processing completed. Results written to output.txt\n");
    return EXIT_SUCCESS;
}
