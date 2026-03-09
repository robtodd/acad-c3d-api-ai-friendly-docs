The abstract base class for point group queries.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesPointGroupQuery\
    [Autodesk.Civil.DatabaseServicesCustomPointGroupQuery](CustomPointGroupQuery.md)\
    [Autodesk.Civil.DatabaseServicesStandardPointGroupQuery](StandardPointGroupQuery.md)\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public abstract class PointGroupQuery
```

#### VB

```
Public MustInherit Class PointGroupQuery
```

#### C++

```
public ref class PointGroupQuery abstract
```

The PointGroupQuery type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [QueryString](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7a66c509-9133-7685-c2f6-01a119cf226a.htm) | Gets the query string for the query. |
|  | [UseCaseSensitiveMatch](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e0d9bb80-5270-3731-6cb3-4e05141e0f6b.htm) | Gets or sets whether string matching (for example, for Raw Descriptions) should be case-sensitive. |

## Remarks

This class represents the base class for all point group queries, standard and custom.
The class cannot be instantiated.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
