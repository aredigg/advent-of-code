#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <unistd.h>
#include <pthread.h>
#include <limits.h>
#include <stdint.h>
#include <stdbool.h>

#define BLINKS 35
#define HARDV 2024

// Define a structure for the hash map
typedef struct HashTable {
    int *keys;
    int *values_int;
    int **values_pair;
    int capacity;
    int size;
} HashTable;

// Function prototypes
HashTable* create_hash_table(int capacity);
void insert_hash_table_int(HashTable *ht, int key, int value);
void insert_hash_table_pair(HashTable *ht, int key, int v1, int v2);
bool contains_key(HashTable *ht, int key);
int get_value_int(HashTable *ht, int key);
int* get_value_pair(HashTable *ht, int key);
void free_hash_table(HashTable *ht);
int count_digits(int n);
int* int_to_pair(int n);
void process_piles(int *pile, size_t pile_size, int* lead, pthread_mutex_t *lock, int **return_pile, size_t *return_pile_size);

// Global Hash Tables
HashTable *VALUE_TABLE1;
HashTable *VALUE_TABLE2;

// Structures for passing data to threads
typedef struct {
    int *pile;
    size_t pile_size;
    int *lead;
    pthread_mutex_t *lock;
    int **return_pile;
    size_t *return_pile_size;
} ThreadData;

// Function to initialize hash tables
void init_hash_tables() {
    VALUE_TABLE1 = create_hash_table(20);
    VALUE_TABLE2 = create_hash_table(200);

    insert_hash_table_int(VALUE_TABLE1, 0, 1);
    for (int n = 1; n < 10; n++) {
        insert_hash_table_int(VALUE_TABLE1, n, n * HARDV);
    }

    for (int n = 1; n < 5; n++) {
        int n_hardv = n * HARDV;
        int* pair = int_to_pair(n_hardv);
        if (pair) {
            insert_hash_table_pair(VALUE_TABLE2, n_hardv, pair[0], pair[1]);
            free(pair);
        }
    }

    for (int n = 5; n < 10; n++) {
        int n_hardv_sq = n * HARDV * HARDV;
        insert_hash_table_int(VALUE_TABLE1, n * HARDV, n_hardv_sq);

        int* pair = int_to_pair(n_hardv_sq);
        if (pair) {
            insert_hash_table_pair(VALUE_TABLE2, n_hardv_sq, pair[0], pair[1]);

            int* sub_pair1 = int_to_pair(pair[0]);
            if (sub_pair1) {
                insert_hash_table_pair(VALUE_TABLE2, pair[0], sub_pair1[0], sub_pair1[1]);
                free(sub_pair1);
            }

            int* sub_pair2 = int_to_pair(pair[1]);
            if (sub_pair2) {
                insert_hash_table_pair(VALUE_TABLE2, pair[1], sub_pair2[0], sub_pair2[1]);
                free(sub_pair2);
            }

            free(pair);
        }
    }
}

// Hash table functions
HashTable* create_hash_table(int capacity) {
    HashTable *ht = (HashTable*)malloc(sizeof(HashTable));
    if (!ht) {
        perror("Failed to allocate hash table");
        exit(1);
    }
    ht->capacity = capacity;
    ht->size = 0;
    ht->keys = (int*)calloc(capacity, sizeof(int));
    ht->values_int = (int*)calloc(capacity, sizeof(int));
    ht->values_pair = (int**)malloc(sizeof(int*) * capacity);
    if (!ht->keys || !ht->values_int || !ht->values_pair) {
        perror("Failed to allocate hash table arrays");
        free_hash_table(ht);
        exit(1);
    }
    for (int i = 0; i < capacity; ++i) {
        ht->keys[i] = -1;  // Mark as empty
        ht->values_pair[i] = NULL;
    }
    return ht;
}

int hash_function(HashTable *ht, int key) {
    return abs(key) % ht->capacity;
}

void resize_hash_table(HashTable *ht);

void insert_hash_table_int(HashTable *ht, int key, int value) {
    if (ht->size >= ht->capacity / 2) {
        resize_hash_table(ht);
    }

    int index = hash_function(ht, key);
    while (ht->keys[index] != -1) {
        index = (index + 1) % ht->capacity;
    }
    ht->keys[index] = key;
    ht->values_int[index] = value;
    ht->values_pair[index] = NULL;
    ht->size++;
}

void insert_hash_table_pair(HashTable *ht, int key, int v1, int v2) {
    if (ht->size >= ht->capacity / 2) {
        resize_hash_table(ht);
    }

    int index = hash_function(ht, key);
    while (ht->keys[index] != -1) {
        index = (index + 1) % ht->capacity;
    }
    ht->keys[index] = key;
    ht->values_pair[index] = (int*)malloc(sizeof(int) * 2);
    if (!ht->values_pair[index]) {
        perror("Failed to allocate pair");
        exit(1);
    }
    ht->values_pair[index][0] = v1;
    ht->values_pair[index][1] = v2;
    ht->size++;
}

void resize_hash_table(HashTable *ht) {
    int new_capacity = ht->capacity * 2;
    int *new_keys = (int*)calloc(new_capacity, sizeof(int));
    int *new_values_int = (int*)calloc(new_capacity, sizeof(int));
    int **new_values_pair = (int**)malloc(sizeof(int*) * new_capacity);
    if (!new_keys || !new_values_int || !new_values_pair) {
        perror("Failed to resize hash table");
        free(new_keys);
        free(new_values_int);
        free(new_values_pair);
        exit(1);
    }

    for (int i = 0; i < new_capacity; ++i) {
        new_keys[i] = -1;
        new_values_pair[i] = NULL;
    }

    int old_capacity = ht->capacity;
    int *old_keys = ht->keys;
    int *old_values_int = ht->values_int;
    int **old_values_pair = ht->values_pair;

    ht->capacity = new_capacity;
    ht->keys = new_keys;
    ht->values_int = new_values_int;
    ht->values_pair = new_values_pair;
    ht->size = 0;
    for (int i = 0; i < old_capacity; ++i) {
        if (old_keys[i] != -1) {
            if (old_values_pair[i] == NULL) {
                insert_hash_table_int(ht, old_keys[i], old_values_int[i]);
            } else {
                insert_hash_table_pair(ht, old_keys[i], old_values_pair[i][0], old_values_pair[i][1]);
                free(old_values_pair[i]);
            }
        }
    }

    free(old_keys);
    free(old_values_int);
    free(old_values_pair);
}

bool contains_key(HashTable *ht, int key) {
    int index = hash_function(ht, key);
    while (ht->keys[index] != -1) {
        if (ht->keys[index] == key) {
            return true;
        }
        index = (index + 1) % ht->capacity;
    }
    return false;
}

int get_value_int(HashTable *ht, int key) {
    int index = hash_function(ht, key);
    while (ht->keys[index] != -1) {
        if (ht->keys[index] == key) {
            return ht->values_int[index];
        }
        index = (index + 1) % ht->capacity;
    }
    return INT_MIN;
}

int* get_value_pair(HashTable *ht, int key) {
    int index = hash_function(ht, key);
    while (ht->keys[index] != -1) {
        if (ht->keys[index] == key) {
            return ht->values_pair[index];
        }
        index = (index + 1) % ht->capacity;
    }
    return NULL;
}

void free_hash_table(HashTable *ht) {
    if (ht) {
        for (int i = 0; i < ht->capacity; ++i) {
            if (ht->values_pair[i]) {
                free(ht->values_pair[i]);
            }
        }
        free(ht->keys);
        free(ht->values_int);
        free(ht->values_pair);
        free(ht);
    }
}

int count_digits(int n) {
    if (n == 0) return 1;
    int count = 0;
    while (n != 0) {
        n /= 10;
        count++;
    }
    return count;
}

int* int_to_pair(int n) {
    int num_digits = count_digits(n);
    if (num_digits % 2 != 0) return NULL;

    int mid = num_digits / 2;
    char str_val[num_digits + 1];
    sprintf(str_val, "%d", n);

    char str_mid[mid + 1];
    strncpy(str_mid, str_val, mid);
    str_mid[mid] = '\0';

    char str_end[num_digits - mid + 1];
    strcpy(str_end, str_val + mid);

    int *pair = malloc(sizeof(int) * 2);
    if (!pair) {
        perror("Failed to allocate pair");
        exit(1);
    }
    pair[0] = atoi(str_mid);
    pair[1] = atoi(str_end);
    return pair;
}

// Thread function to process piles
void process_piles(int *pile, size_t pile_size, int* lead, pthread_mutex_t *lock, int **return_pile, size_t *return_pile_size) {
    int *temp_pile = malloc(sizeof(int) * pile_size * 2); // allocating enough space for potential splits
    if (!temp_pile) {
        perror("Failed to allocate temporary pile");
        exit(1);
    }
    memcpy(temp_pile, pile, sizeof(int) * pile_size);

    bool print_process = false;
    if (*lead == -1) {
        pthread_mutex_lock(lock);
        if (*lead == -1) {
            *lead = (int)getpid();
            print_process = true;
        }
        pthread_mutex_unlock(lock);
    }

    double start = (double)clock() / CLOCKS_PER_SEC;
    double previous = start;
    int temp_size = (int)pile_size;

    for (int i = 0; i < BLINKS; i++) {
        if (print_process) {
            double lap_time = ((double)clock() / CLOCKS_PER_SEC) - start;
            printf("%2d %7.2f s, next est %7.2f s, %7.2f s. lead stones %zu\n", i + 1, lap_time, lap_time + previous, lap_time + lap_time + previous, pile_size);
            previous = lap_time;
        }

        for (int index = 0; index < temp_size; index++) {
            if (contains_key(VALUE_TABLE1, temp_pile[index])) {
                temp_pile[index] = get_value_int(VALUE_TABLE1, temp_pile[index]);
            } else if (contains_key(VALUE_TABLE2, temp_pile[index])) {
                int* pair = get_value_pair(VALUE_TABLE2, temp_pile[index]);
                if (pair != NULL) {
                    temp_pile[index] = pair[0];
                    temp_pile[temp_size] = pair[1];
                    temp_size++;
                }
            } else if ((temp_pile[index] > 9 || (temp_pile[index] >= 10000 && temp_pile[index] < 100000)) && (count_digits(temp_pile[index]) % 2) == 0) {
                int stone_len = count_digits(temp_pile[index]);
                int mid = stone_len / 2;
                char str_val[stone_len + 1];
                sprintf(str_val, "%d", temp_pile[index]);
                char str_mid[mid + 1];
                strncpy(str_mid, str_val, mid);
                str_mid[mid] = '\0';
                char str_end[stone_len - mid + 1];
                strcpy(str_end, str_val + mid);

                temp_pile[index] = atoi(str_mid);
                temp_pile[temp_size] = atoi(str_end);
                temp_size++;
            } else {
                temp_pile[index] *= HARDV;
            }
        }
    }

    *return_pile = (int*)malloc(sizeof(int) * temp_size);
    if (!(*return_pile)) {
        perror("Failed to allocate return pile");
        free(temp_pile);
        exit(1);
    }
    memcpy(*return_pile, temp_pile, sizeof(int) * temp_size);
    *return_pile_size = temp_size;
    free(temp_pile);
}

// Main function
int main() {
    init_hash_tables();

    FILE *input_file = fopen("aoc11.text-30.out", "r");
    if (!input_file) {
        perror("Error opening input file");
        return 1;
    }

    FILE *output_file = fopen("aoc11.text-30.out-35.out", "w");
    if (!output_file) {
        perror("Error opening output file");
        fclose(input_file);
        return 1;
    }

    char *line = NULL;
    size_t line_len = 0;
    ssize_t read;

    while ((read = getline(&line, &line_len, input_file)) != -1) {
        int stones[10000];  // Assuming a max of 10000 stones per line
        size_t stones_count = 0;

        // Tokenize the input line and store stones
        char *token = strtok(line, " ");
        while (token != NULL) {
            stones[stones_count++] = atoi(token);
            token = strtok(NULL, " ");
        }

        int n_cores = 1;
        long cores = sysconf(_SC_NPROCESSORS_ONLN);
        if (cores > 0) {
            n_cores = (int) cores;
        }

        for (size_t i = 0; i < stones_count; i += n_cores) {
            printf("\033[2J\033[H");
            printf("Stones %zu-%zu of %zu. Now %zu\n", i, i + n_cores, stones_count, 0);

            size_t pile_size = (i + n_cores <= stones_count) ? n_cores : stones_count - i;

            int *pile = malloc(pile_size * sizeof(int));
            if (!pile) {
                perror("Failed to allocate pile");
                break;
            }
            memcpy(pile, &stones[i], pile_size * sizeof(int));

            int *return_pile = NULL;
            size_t return_pile_size = 0;

            pthread_mutex_t lock;
            pthread_mutex_init(&lock, NULL);
            int lead = -1;

            process_piles(pile, pile_size, &lead, &lock, &return_pile, &return_pile_size);

            for (size_t k = 0; k < return_pile_size; k++) {
                fprintf(output_file, "%d ", return_pile[k]);
            }
            fprintf(output_file, "\n");

            free(return_pile);
            pthread_mutex_destroy(&lock);
            free(pile);
        }
    }

    free(line);
    fclose(input_file);
    fclose(output_file);

    free_hash_table(VALUE_TABLE1);
    free_hash_table(VALUE_TABLE2);

    return 0;
}
