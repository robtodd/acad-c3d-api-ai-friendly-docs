A set of rules for structure objects.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              [Autodesk.Civil.DatabaseServices.StylesStyleBase](StyleBase.md)\
                [Autodesk.Civil.DatabaseServices.StylesNetworkRuleSetStyle](NetworkRuleSetStyle.md)\
                  Autodesk.Civil.DatabaseServices.StylesStructureRuleSetStyle\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class StructureRuleSetStyle : NetworkRuleSetStyle
```

#### VB

```
Public NotInheritable Class StructureRuleSetStyle
	Inherits NetworkRuleSetStyle
```

#### C++

```
public ref class StructureRuleSetStyle sealed : public NetworkRuleSetStyle
```

The StructureRuleSetStyle type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [CreateBy](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1179ac4a-7c00-621c-b8e6-095957e502c4.htm) | Gets or Sets the "Created by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateCreated](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/cf920906-27f1-f000-c883-c653a0f53715.htm) | Gets the "Date created" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateModified](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a71dd911-26ea-71ab-9d32-14b339d8ab33.htm) | Gets the "Date modified" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [ModifiedBy](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ba8986c2-24cf-5f8f-8eff-4ed49b9fbc13.htm) | Gets the "Modified by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/95ddfb29-1f21-cb76-e3d5-a3a94d376332.htm) | Sets the "Name" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [RulesCount](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1a45339c-b5a2-6120-c323-28b77de8e477.htm) | Gets the count of all rules belonging to this network rule set.  (Inherited from [NetworkRuleSetStyle](NetworkRuleSetStyle.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [CloneAndAddRule](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/9400c23f-dad6-2614-2833-56b9c490a14d.htm) | Add a copy of input source rule to rule set.  (Inherited from [NetworkRuleSetStyle](NetworkRuleSetStyle.md)) |
|  | [CopyAsSibling](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/df096840-3077-60d3-8091-c960eaad5cfd.htm) | Copy the current style and add it to the parent node as a sibling.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [ExportTo(Database, StyleConflictResolverType)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2efdddc4-7813-8c83-fa66-315b3a895ca7.htm) | Exports the current style to another drawing.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [GetRuleIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3e2c795c-7683-54b6-6696-484e46394911.htm) | Gets the objectId collection of all rules belonging to this network rule set.  (Inherited from [NetworkRuleSetStyle](NetworkRuleSetStyle.md)) |
|  | [RemoveAllRules](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0275cec6-1946-399a-328d-db3fef6beaa3.htm) | Remove all the rules belonging to the rule set.  (Inherited from [NetworkRuleSetStyle](NetworkRuleSetStyle.md)) |
|  | [RemoveRule](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a22d3148-3201-3aef-9903-20ec0422c570.htm) | Remove the specified rule from rule set.  (Inherited from [NetworkRuleSetStyle](NetworkRuleSetStyle.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
