A custom PointGroup query.

## Inheritance Hierarchy

SystemObject\
  [Autodesk.Civil.DatabaseServicesPointGroupQuery](PointGroupQuery.md)\
    Autodesk.Civil.DatabaseServicesCustomPointGroupQuery\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public class CustomPointGroupQuery : PointGroupQuery
```

#### VB

```
Public Class CustomPointGroupQuery
	Inherits PointGroupQuery
```

#### C++

```
public ref class CustomPointGroupQuery : public PointGroupQuery
```

The CustomPointGroupQuery type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [CustomPointGroupQuery](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/03493150-1476-e6ea-821d-3cfec141e16c.htm) | Initializes a new instance of the CustomPointGroupQuery class |

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [QueryString](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a61ce5f9-5cfc-7c95-e677-ec11e9d228d9.htm) | Gets or sets the query string. |
|  | [UseCaseSensitiveMatch](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e0d9bb80-5270-3731-6cb3-4e05141e0f6b.htm) | Gets or sets whether string matching (for example, for Raw Descriptions) should be case-sensitive.  (Inherited from [PointGroupQuery](PointGroupQuery.md)) |

## Remarks

This type of query provides direct access to the query string, which
allows you to write complex point selectors.
See the StandardPointGroupQuery for an object that lets you construct
a query by setting Include and Exclude properties for point properties
such as point numbers and raw descriptions.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
