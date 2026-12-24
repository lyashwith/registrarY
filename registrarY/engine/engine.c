#include<stdio.h>
#include<string.h>
#include<stdlib.h>

void dump_database(char databasename[],char database[]){
    FILE *databasefile=fopen(strcat(databasename,"eL"),"w");
    if (databasefile == NULL) {
        return 1;
    }

}