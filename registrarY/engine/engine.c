#include <stdio.h>

int dump_database(const char *databasename, const char *database) {
    char filename[256];
    snprintf(filename, sizeof(filename), "%s.eL", databasename);

    FILE *file = fopen(filename, "w");
    if (file == NULL) {
        return 1;
    }

    fputs(database, file);
    fclose(file);
    return 0;
}