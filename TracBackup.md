# Trac Backup
[[TracGuideToc]]

Since Trac uses a database backend, some extra care is required to safely create a backup of a [project environment](TracEnvironment). Luckily, [trac-admin](TracAdmin) has a command to make backups easier: ```hotcopy```.

  _Note: Trac uses the ```hotcopy``` nomenclature to match that of [Subversion](http://subversion.tigris.org/), to make it easier to remember when managing both Trac and Subversion servers._

## Creating a Backup
To create a backup of a live [[TracEnvironment]], simply run:
```

  $ trac-admin /path/to/projenv hotcopy /path/to/backupdir

```

[trac-admin](TracAdmin) will lock the database while copying.''

The resulting backup directory is safe to handle using standard file-based backup tools like ```tar``` or ```dump```/```restore```.

Please, note, that hotcopy command does not overwrite target directory and when such exists, hotcopy ends with error: ```Command failed: [Errno 17] File exists:``` This is discussed in [trac:ticket:3198 #3198].

### Restoring a Backup
Backups are simply a copied snapshot of the entire [project environment](TracEnvironment) directory, including the SQLite database. 

To restore an environment from a backup, simply stop the process running Trac (i.e. the Web server or [tracd](TracStandalone)), restore the directory structure from the backup and restart the service.

  _Note: Automatic backup of environments that don't use SQLite as database backend is not supported at this time. As a workaround, we recommend that you stop the server, copy the environment directory, and make a backup of the database using whatever mechanism is provided by the database system._

----
See also: [[TracAdmin]], [[TracEnvironment]], [[TracGuide]], [[TracMigrate]]



**Source:** http://trac.wikidpad2.webfactional.com/wiki/TracBackup

