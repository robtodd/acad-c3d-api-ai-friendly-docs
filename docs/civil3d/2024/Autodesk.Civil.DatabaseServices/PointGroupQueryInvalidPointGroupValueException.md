This exception is thrown when the value for a PointGroup field in a query is
invalid.

A PointGroupQueryInvalidPointGroupValueException is thrown by the PointGroup.SetQuery()
method when the query sets the PointGroup field to an invalid value. This happens
when the PointGroup field is set to a point group name that does not exist,
or when it is the name of the point group on which the query is being set.

## Inheritance Hierarchy

SystemObject\
  SystemException\
    SystemSystemException\
      SystemArgumentException\
        Autodesk.Civil.DatabaseServicesPointGroupQueryInvalidPointGroupValueException\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public class PointGroupQueryInvalidPointGroupValueException : ArgumentException
```

#### VB

```
Public Class PointGroupQueryInvalidPointGroupValueException
	Inherits ArgumentException
```

#### C++

```
public ref class PointGroupQueryInvalidPointGroupValueException : public ArgumentException
```

The PointGroupQueryInvalidPointGroupValueException type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [InvalidPointGroup](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/23c8c818-60da-d50e-8a83-b9f3f5499489.htm) | Returns the name of the invalid point group. |
|  | Message | Gets the error message and the parameter name, or only the error message if no parameter name is set. (Inherited from ArgumentException) |
|  | ParamName | Gets the name of the parameter that causes this exception. (Inherited from ArgumentException) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | GetObjectData | Sets the SerializationInfo object with the parameter name and additional exception information. (Inherited from ArgumentException) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
