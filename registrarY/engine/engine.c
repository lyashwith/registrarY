#include<stdio.h>
#include<string.h>
#include<stdlib.h>

int dump_database(char databasename[],char database[]){
    FILE *databasefile=fopen(strcat(databasename,"eL"),"w");
    if (databasefile == NULL) {
        return 1;
    }

}

void main(){
    char database[sizeof(char)],databasename[sizeof(char)];
    printf("hello");
}