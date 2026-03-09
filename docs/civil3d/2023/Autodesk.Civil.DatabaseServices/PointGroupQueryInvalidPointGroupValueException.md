This exception is thrown when the value for a PointGroup field in a query is
invalid.

A PointGroupQueryInvalidPointGroupValueException is thrown by the PointGroup.SetQuery()
method when the query sets the PointGroup field to an invalid value. This happens
when the PointGroup field is set to a point group name that does not exist,
or when it is the name of the point group on which the query is being set.

**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public class PointGroupQueryInvalidPointGroupValueException : ArgumentException
```

#### Visual Basic

```
Public Class PointGroupQueryInvalidPointGroupValueException _
	Inherits ArgumentException
```

#### Visual C++

```
public ref class PointGroupQueryInvalidPointGroupValueException : public ArgumentException
```

## Inheritance Hierarchy

System.Object\
  System.Exception\
    System.SystemException\
      System.ArgumentException\
        Autodesk.Civil.DatabaseServices.PointGroupQueryInvalidPointGroupValueException\

## See Also

[PointGroupQueryInvalidPointGroupValueException Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/16d43492-70b5-9599-39d0-9ba2f5150a9d.htm)

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
