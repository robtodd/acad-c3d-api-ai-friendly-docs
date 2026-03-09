**Namespace:** [Autodesk.Civil](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public enum SurveyStatus
```

#### Visual Basic

```
Public Enumeration SurveyStatus
```

#### Visual C++

```
public enum class SurveyStatus
```

## Members

|  | Member name | Value | Description |
|  | StatusOk | 0 |  |
|  | FdbStatusCorruption | 5 |  |
|  | FdbStatusNoName | 6 |  |
|  | FdbStatusDuplicateName | 7 |  |
|  | FdbStatusDatabaseDoesNotExist | 8 |  |
|  | FdbStatusNotFound | 9 |  |
|  | FdbStatusDuplicateDbName | 10 |  |
|  | FdbStatusDbNoName | 11 |  |
|  | FdbStatusDatabaseDirectoryNotWritable | 12 |  |
|  | FdbStatusDatabaseNotReadable | 13 |  |
|  | FdbStatusDatabaseNotWritable | 14 |  |
|  | EdbStatusCorruption | 15 |  |
|  | EdbStatusNoName | 16 |  |
|  | EdbStatusDuplicateName | 17 |  |
|  | EdbStatusDatabaseDoesNotExist | 18 |  |
|  | EdbStatusNotFound | 19 |  |
|  | EdbStatusDuplicateDbName | 20 |  |
|  | EdbStatusDbNoName | 21 |  |
|  | EdbStatusDatabaseDirectoryNotWritable | 22 |  |
|  | EdbStatusDatabaseNotReadable | 23 |  |
|  | EdbStatusDatabaseNotWritable | 24 |  |
|  | SdbStatusCorruption | 25 |  |
|  | SdbStatusDatabaseDoesNotExist | 26 |  |
|  | SdbStatusDatabaseDirectoryNotWritable | 27 |  |
|  | SdbStatusDatabaseNotReadable | 28 |  |
|  | SdbStatusDatabaseNotWritable | 29 |  |
|  | SdbStatusDatabaseNotOpen | 30 |  |
|  | SdbStatusDatabaseVersionNewerThanSupported | 31 |  |
|  | SdbStatusDatabaseVersionCanNotBeUpgraded | 32 |  |
|  | SdbStatusDatabaseNeedMigration | 33 |  |
|  | SdbStatusDatabaseAccessPermissionDenied | 34 |  |
|  | SdbStatusDatabaseCreateCacheCopyFailed | 35 |  |
|  | SdbStatusDatabaseDuplicateProjectGUID | 36 |  |
|  | SdbStatusDatabaseProjectInfoMissingOrFailedToCreate | 37 |  |
|  | FigStatusNoName | 38 |  |
|  | FigStatusNotFound | 39 |  |
|  | FigStatusNodeNotFound | 40 |  |
|  | FigStatusRecalcNotPermitted | 41 |  |
|  | FigStatusRecalcFailed | 42 |  |
|  | NetStatusNoName | 43 |  |
|  | NetStatusDuplicateName | 44 |  |
|  | NetStatusNotFound | 45 |  |
|  | NetStatusNoFileSpecified | 46 |  |
|  | ObsStatusNotFound | 47 |  |
|  | StpStatusNotFound | 48 |  |
|  | TrvStatusNoName | 49 |  |
|  | TrvStatusNotFound | 50 |  |
|  | TrvStatusNodeNotFound | 51 |  |
|  | TrvStatusDuplicateName | 52 |  |
|  | PrjStatusInsertError | 53 |  |
|  | PrjStatusWrongSvProject | 54 |  |
|  | PrjStatusWrongVaultProject | 55 |  |
|  | SdxStatusDatabaseNotOpen | 56 |  |
|  | SdxStatusDatabaseNotReadable | 57 |  |
|  | SdxStatusDatabaseNotWritable | 58 |  |
|  | SdxStatusDefFileNotAvailable | 59 |  |
|  | SdxStatusDatabaseNotAvailable | 60 |  |
|  | SdxStatusActiveDrawingRequiredToOpen | 61 |  |
|  | SdxStatusSchemaNotOpen | 62 |  |
|  | SdxStatusSchemaNotOpenForWrite | 63 |  |
|  | SdxStatusSchemaAttributeNotDefined | 64 |  |
|  | SdxStatusSchemaAttributeInUse | 65 |  |
|  | SdxStatusSchemaInvalidAttributeDefinitionParameter | 66 |  |
|  | SdxStatusSchemaDuplicateClassAttributeName | 67 |  |
|  | SdxStatusSchemaAttributeDefinitionNotFound | 68 |  |
|  | SdxStatusSchemaInternalError | 69 |  |
|  | SdxStatusDataObjectNotOpen | 71 |  |
|  | SdxStatusDataObjectNotOpenForWrite | 72 |  |
|  | SdxStatusDataWrongAttrClass | 73 |  |
|  | SdxStatusDataCollectionNotFound | 74 |  |
|  | SdxStatusDataRecordNotFound | 75 |  |
|  | SdxStatusDataCreateCollectionFailed | 76 |  |
|  | SdxStatusDataObjectNotFound | 77 |  |
|  | SdxStatusDataMultipleRecordsNotSupported | 78 |  |
|  | SetStatusFileNotAvailable | 79 |  |
|  | SetStatusFileNotReadable | 80 |  |
|  | SetStatusFileNotWritable | 81 |  |
|  | SetStatusFileNotCorrectType | 82 |  |
|  | GrpStatusNotFound | 83 |  |
|  | GrpStatusDuplicateName | 84 |  |
|  | GrpStatusNoName | 85 |  |
|  | TranslateDbInvalidInput | 86 |  |
|  | ImpEventStatusNoName | 87 |  |
|  | ImpEventStatusDuplicateName | 88 |  |
|  | ImpEventStatusNotFound | 89 |  |
|  | ImpEventStatusImportDuplicateFileFound | 90 |  |
|  | ImpEventStatusImportFileNotFound | 91 |  |
|  | ImpEventStatusPointFormatNotFound | 92 |  |
|  | ImpEventStatusF2FCodingConventionNotFound | 93 |  |
|  | PointStatusConflictPointIgnored | 94 |  |
|  | PointStatusConflictAbortProcess | 95 |  |
|  | LogStatusLogFileNotFound | 96 |  |
|  | LogStatusXslFileNotFound | 97 |  |
|  | LogStatusXmlCouldNotBeGenerated | 98 |  |
|  | LogStatusHtmlFileNotGenerated | 99 |  |
|  | LogStatusOldHtmlFileNotDeleted | 100 |  |
|  | MetaQueryStatusNoName | 101 |  |
|  | MetaQueryStatusDuplicateName | 102 |  |
|  | MetaQueryStatusNotFound | 103 |  |
|  | MetaQueryStatusQueryDataFileMissing | 104 |  |

## See Also

[Autodesk.Civil Namespace](_index.md)
